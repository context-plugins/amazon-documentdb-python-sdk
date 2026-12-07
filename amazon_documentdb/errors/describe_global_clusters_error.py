from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeGlobalClustersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeGlobalClustersError:
    def map(self, status_code: int, content: bytes) -> DescribeGlobalClustersErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_global_clusters_error_mapper: Final[
    ErrorMapper[DescribeGlobalClustersErrorBody]
] = _DescribeGlobalClustersError()
