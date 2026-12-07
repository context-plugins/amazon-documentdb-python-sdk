from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreDbClusterToPointInTimeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreDbClusterToPointInTimeError:
    def map(self, status_code: int, content: bytes) -> RestoreDbClusterToPointInTimeErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_db_cluster_to_point_in_time_error_mapper: Final[
    ErrorMapper[RestoreDbClusterToPointInTimeErrorBody]
] = _RestoreDbClusterToPointInTimeError()
