from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeDbSubnetGroupsMessage(SdkBaseModel):
    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """The name of the subnet group to return details for."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class DescribeDbSubnetGroupsMessageDict(TypedDict):
    db_subnet_group_name: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
