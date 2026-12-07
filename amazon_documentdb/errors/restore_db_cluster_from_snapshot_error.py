from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreDbClusterFromSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreDbClusterFromSnapshotError:
    def map(self, status_code: int, content: bytes) -> RestoreDbClusterFromSnapshotErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_db_cluster_from_snapshot_error_mapper: Final[
    ErrorMapper[RestoreDbClusterFromSnapshotErrorBody]
] = _RestoreDbClusterFromSnapshotError()
