import logging

from typing import (
    Any,
    Iterable,
    List,
    Optional,
    Tuple,
    Type,
    Union,
    get_type_hints,
)

from telegram import Update
from telegram.ext import CallbackContext

from repository.mongo.base import MongoBase
from repository.mongo.models.model import Model
from repository.mongo.utils.query import Query


logger = logging.getLogger(__name__)


def get_entity(
    model: Model,
    query: Query,
    update: Optional[Update] = None,
    context: Optional[CallbackContext] = None,
) -> MongoBase:
    if isinstance(update, Update):
        query.load_values(update)
    elif isinstance(context, CallbackContext):
        query.load_values(context)
    else:
        raise ValueError("É preciso informar ou update ou context.")

    return get_entity_by_alt_id(model=model, query=query)


def get_entity_by_alt_id(model: Model, query: Query) -> MongoBase:
    query_dict = query.query
    entity = model.get(query=query_dict)

    return entity


def save_entity(
    entity: MongoBase,
    entity_type: Type[MongoBase],
    model: Model,
    query: Query,
) -> MongoBase:
    if not isinstance(entity, entity_type):
        raise TypeError(
            f"entity precisa ser do tipo {entity_type}. "
            f"Tipo: {type(entity).__name__}."
        )

    model.save(entity)
    query.clear_values()
    query.load_values(entity)
    retrieved_entity = get_entity_by_alt_id(model=model, query=query)
    logger.info(f"{entity_type.__name__} salvo com " f"{query}'")

    return retrieved_entity


def update_entity(
    args: Iterable[Tuple[str, Any]],
    entity_type: Type[MongoBase],
    model: Model,
    query: Query,
    entity: Optional[MongoBase] = None,
    update: Optional[Update] = None,
) -> Optional[MongoBase]:
    if isinstance(update, Update) and entity is None:
        entity = get_entity(
            model=model,
            query=query,
            update=update,
            context=None,
        )

    if entity is None:
        raise ValueError(
            "entity não foi informada e não foi possível obtê-la a partir da "
            f'query: "{query!r}".'
        )
    if not isinstance(entity, entity_type):
        raise TypeError(
            f"entity precisa ser do tipo {entity_type}. "
            f"Tipo: {type(entity).__name__}."
        )

    is_updated = False
    retrieved_entity = None
    group_type_hints = get_type_hints(entity)
    for attr, value in args:
        if entity.has_updatable_attr(attr):
            group_attr_type = group_type_hints[attr]
            if group_attr_type == type(value):
                setattr(entity, attr, value)
                is_updated = True
            else:
                logger.warning(
                    f"O atributo '{attr}' não pode ser atualizado com o valor "
                    f"do tipo {type(value).__name__}, pois o tipo esperado é "
                    f"{type(group_attr_type).__name__}."
                )
        else:
            logger.warning(
                f"Group não possui ou não pode alterar o atributo '{attr}'."
            )

    if is_updated:
        model.save(entity)
        retrieved_entity = get_entity_by_alt_id(model=model, query=query)

        return retrieved_entity


def exists_entity(
    model: Model,
    query: Query,
    _id: Any = None,
    update: Optional[Update] = None,
    context: Optional[CallbackContext] = None,
) -> bool:
    if isinstance(update, Update):
        query.load_values_if_none(update)
    if isinstance(context, CallbackContext):
        query.load_values_if_none(context)
    if None in query.values and _id is None:
        raise ValueError(
            "A query possui valores None que não foram carregados "
            "com o update e o context. "
            f"O _id também não foi informado ({_id}). "
            f"Valores de query: {query.values}."
        )

    query_dict = query.query
    return model.exists(_id=_id, query=query_dict)


def get_entity_fields(
    model: Model, query: Query, fields: Union[dict, List[str], str]
) -> Union[dict, Any]:
    retrieve = model.get(query=query, fields=fields)
    if isinstance(fields, str):
        return retrieve[fields]
    if isinstance(fields, (dict, list)):
        return {field: retrieve.get(field) for field in fields}


def get_mongo_id(query: Query) -> Any:
    query_dict = query.query
    if "_id" in query_dict:
        return query_dict["_id"]
    else:
        key = next(iter(query_dict.keys()))
        return query_dict[key]
