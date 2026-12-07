from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbClusters2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbClusters2Error:
    def map(self, status_code: int, content: bytes) -> DescribeDbClusters2ErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_clusters2_error_mapper: Final[ErrorMapper[DescribeDbClusters2ErrorBody]] = _DescribeDbClusters2Error()
