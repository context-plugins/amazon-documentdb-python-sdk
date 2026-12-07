from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbSubnetGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbSubnetGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeDbSubnetGroupsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_subnet_groups_error_mapper: Final[
    ErrorMapper[DescribeDbSubnetGroupsErrorBody]
] = _DescribeDbSubnetGroupsError()
