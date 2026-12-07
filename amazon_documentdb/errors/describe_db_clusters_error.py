from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbClustersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbClustersError:
    def map(self, status_code: int, content: bytes) -> DescribeDbClustersErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_clusters_error_mapper: Final[ErrorMapper[DescribeDbClustersErrorBody]] = _DescribeDbClustersError()
