from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type import SourceTypeOrStr
from .filter import Filter, FilterDict


class ActionDescribeEventsRequest(SdkBaseModel):
    action: Literal["DescribeEvents"] = Field(default="DescribeEvents", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """The identifier of the event source for which events are returned. If not specified, then all sources are included
    in the response. Constraints: If SourceIdentifier is provided, SourceType must also be provided. If the source type
    is DBInstance, a DBInstanceIdentifier must be provided. If the source type is DBSecurityGroup, a DBSecurityGroupName
    must be provided. If the source type is DBParameterGroup, a DBParameterGroupName must be provided. If the source
    type is DBSnapshot, a DBSnapshotIdentifier must be provided. Cannot end with a hyphen or contain two consecutive
    hyphens."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="SourceType")
    """The event source to retrieve events for. If no value is specified, all events are returned."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The beginning of the time interval to retrieve events for, specified in ISO 8601 format. Example:
    2009-07-08T18:00Z"""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end of the time interval for which to retrieve events, specified in ISO 8601 format. Example:
    2009-07-08T18:00Z"""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The number of minutes to retrieve events for. Default: 60"""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """A list of event categories that trigger notifications for an event notification subscription."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeEventsRequestDict(TypedDict):
    action: Literal["DescribeEvents"]
    version: Literal["2014-10-31"]
    source_identifier: NotRequired[str]
    source_type: NotRequired[SourceTypeOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    event_categories: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
