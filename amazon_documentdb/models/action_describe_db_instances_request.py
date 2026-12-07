from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDbInstancesRequest(SdkBaseModel):
    action: Literal["DescribeDBInstances"] = Field(default="DescribeDBInstances", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    """The user-provided instance identifier. If this parameter is specified, information from only the specific
    instance is returned. This parameter isn't case sensitive. Constraints: If provided, must match the identifier of an
    existing DBInstance."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """A filter that specifies one or more instances to describe. Supported filters: db-cluster-id - Accepts cluster
    identifiers and cluster Amazon Resource Names (ARNs). The results list includes only the information about the
    instances that are associated with the clusters that are identified by these ARNs. db-instance-id - Accepts instance
    identifiers and instance ARNs. The results list includes only the information about the instances that are
    identified by these ARNs."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeDbInstancesRequestDict(TypedDict):
    action: Literal["DescribeDBInstances"]
    version: Literal["2014-10-31"]
    db_instance_identifier: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
