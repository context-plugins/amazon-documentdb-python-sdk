from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbClusterSnapshotsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbClusterSnapshotsError:
    def map(self, status_code: int, content: bytes) -> DescribeDbClusterSnapshotsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_cluster_snapshots_error_mapper: Final[
    ErrorMapper[DescribeDbClusterSnapshotsErrorBody]
] = _DescribeDbClusterSnapshotsError()
