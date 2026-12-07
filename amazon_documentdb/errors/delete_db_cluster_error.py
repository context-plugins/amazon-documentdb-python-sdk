from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDbClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDbClusterError:
    def map(self, status_code: int, content: bytes) -> DeleteDbClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_db_cluster_error_mapper: Final[ErrorMapper[DeleteDbClusterErrorBody]] = _DeleteDbClusterError()
