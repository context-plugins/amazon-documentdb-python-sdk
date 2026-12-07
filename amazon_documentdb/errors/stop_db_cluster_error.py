from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopDbClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopDbClusterError:
    def map(self, status_code: int, content: bytes) -> StopDbClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_db_cluster_error_mapper: Final[ErrorMapper[StopDbClusterErrorBody]] = _StopDbClusterError()
