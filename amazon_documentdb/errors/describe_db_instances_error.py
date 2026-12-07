from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbInstancesError:
    def map(self, status_code: int, content: bytes) -> DescribeDbInstancesErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_instances_error_mapper: Final[ErrorMapper[DescribeDbInstancesErrorBody]] = _DescribeDbInstancesError()
