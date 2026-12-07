from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDbClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDbClusterError:
    def map(self, status_code: int, content: bytes) -> CreateDbClusterErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_db_cluster_error_mapper: Final[ErrorMapper[CreateDbClusterErrorBody]] = _CreateDbClusterError()
