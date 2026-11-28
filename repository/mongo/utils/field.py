from enum import Enum
from typing import Any, Optional, Type, Union


class QueryField:
    def __init__(
        self,
        field: Union[str, Enum],
        value: Any = None,
        value_type: Type[Any] = None,
        field_aliases: Optional[Union[Enum, str, tuple]] = None,
    ):
        self.field = self.normalize_field(field)
        self.value = value
        self.value_type = value_type
        self.field_aliases = self.normalize_field_aliases(field_aliases)
        self.check_value_type()

    def __str__(self):
        return f"{{{self.field!r}: {self.value!r}}}"

    def __repr__(self):
        return (
            f"{self.__class__.__name__}"
            f"({self.field!r}={self.value!r} {self.value_type})"
        )

    def __eq__(self, other):
        if not isinstance(other, QueryField):
            return False
        return (
            self.field == other.field
            and self.value == other.value
            and self.value_type == other.value_type
        )

    def normalize_field(self, field: Union[str, Enum]):
        return field.value if isinstance(field, Enum) else str(field)

    def normalize_field_aliases(
        self, field_alias: Optional[Union[Enum, str, tuple]]
    ):
        if field_alias is None:
            return tuple()
        elif isinstance(field_alias, tuple):
            return tuple(self.normalize_field(alias) for alias in field_alias)
        else:
            return (self.normalize_field(field_alias),)

    def equal_field(self, field: Union[str, Enum]) -> bool:
        field = self.normalize_field(field)
        return self.field == field

    def equal_value(self, value: Any) -> bool:
        return self.value == value

    def equal_value_type(self, value_type: Type[Any]) -> bool:
        return self.value_type == value_type

    def check_value_type(self):
        if self.value_type is not None and self.value is not None:
            if not isinstance(self.value, self.value_type):
                raise TypeError(
                    f"Valor do campo {self.field!r} precisa ser do tipo "
                    f"{self.value_type}. Tipo: {type(self.value).__name__}."
                )

    def load_value(self, obj: Any):
        updated = False
        fields = (self.field, *self.field_aliases)
        for field in fields:
            value = obj
            try:
                for attr in field.split("."):
                    value = getattr(value, attr)
                self.value = value
                self.check_value_type()
                updated = True
                break
            except AttributeError:
                pass

        if updated is False:
            raise AttributeError(
                f"Objeto não possui o atributo {self.field!r}."
            )

    def clear_value(self):
        self.value = None

    @property
    def query(self) -> dict:
        return {self.field: self.value}


if __name__ == "__main__":
    print(" START LOCAL TEST ".center(79, "="))

    qf = QueryField("test", 123, int, field_aliases="num")
    print("STR:", qf)
    print("REPR:", repr(qf))
    print("QUERY:", qf.query)
    print("ALIASES:", qf.field_aliases)

    print(" END LOCAL TEST ".center(79, "="))
