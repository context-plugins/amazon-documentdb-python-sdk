from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeServerlessV2PlatformVersionsRequest(SdkBaseModel):
    action: Literal["DescribeServerlessV2PlatformVersions"] = Field(
        default="DescribeServerlessV2PlatformVersions", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    serverless_v2_platform_version: Optional[str] = Field(default=UNSET, alias="ServerlessV2PlatformVersion")
    """A specific platform version to return details for. Example: 3"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The database engine to return platform version details for."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter isn't currently supported."""

    default_only: Optional[bool] = Field(default=UNSET, alias="DefaultOnly")
    """Specifies whether to return only the default platform versions for each engine. The default platform version is
    the version used for new DB clusters."""

    include_all: Optional[bool] = Field(default=UNSET, alias="IncludeAll")
    """Specifies whether to also include platform versions that are no longer in use. If you don't specify a value, the
    response includes only active platform versions."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeServerlessV2PlatformVersionsRequestDict(TypedDict):
    action: Literal["DescribeServerlessV2PlatformVersions"]
    version: Literal["2014-10-31"]
    serverless_v2_platform_version: NotRequired[str]
    engine: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    default_only: NotRequired[bool]
    include_all: NotRequired[bool]
    max_records: NotRequired[int]
    marker: NotRequired[str]
