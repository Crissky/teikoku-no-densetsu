from typing import Any, Union

from teikoku.enum.stats import GenericStatsEnum
from teikoku.stats.generic import GenericStats


def get_item_stats(
    stats_object: GenericStats, key: Union[GenericStatsEnum, str]
) -> Any: ...
