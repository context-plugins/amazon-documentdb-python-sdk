from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDbCluster2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDbCluster2Error:
    def map(self, status_code: int, content: bytes) -> DeleteDbCluster2ErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_db_cluster2_error_mapper: Final[ErrorMapper[DeleteDbCluster2ErrorBody]] = _DeleteDbCluster2Error()
