from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDbClusterSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDbClusterSnapshotError:
    def map(self, status_code: int, content: bytes) -> CreateDbClusterSnapshotErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_db_cluster_snapshot_error_mapper: Final[
    ErrorMapper[CreateDbClusterSnapshotErrorBody]
] = _CreateDbClusterSnapshotError()
