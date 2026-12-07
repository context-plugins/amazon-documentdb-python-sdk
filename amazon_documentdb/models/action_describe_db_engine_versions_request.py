from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDbEngineVersionsRequest(SdkBaseModel):
    action: Literal["DescribeDBEngineVersions"] = Field(default="DescribeDBEngineVersions", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The database engine to return."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The database engine version to return. Example: 3.6.0"""

    db_parameter_group_family: Optional[str] = Field(default=UNSET, alias="DBParameterGroupFamily")
    """The name of a specific parameter group family to return details for. Constraints: If provided, must match an
    existing DBParameterGroupFamily."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    default_only: Optional[bool] = Field(default=UNSET, alias="DefaultOnly")
    """Indicates that only the default version of the specified engine or engine and major version combination is
    returned."""

    list_supported_character_sets: Optional[bool] = Field(default=UNSET, alias="ListSupportedCharacterSets")
    """If this parameter is specified and the requested engine supports the CharacterSetName parameter for
    CreateDBInstance, the response includes a list of supported character sets for each engine version."""

    list_supported_timezones: Optional[bool] = Field(default=UNSET, alias="ListSupportedTimezones")
    """If this parameter is specified and the requested engine supports the TimeZone parameter for CreateDBInstance, the
    response includes a list of supported time zones for each engine version."""


class ActionDescribeDbEngineVersionsRequestDict(TypedDict):
    action: Literal["DescribeDBEngineVersions"]
    version: Literal["2014-10-31"]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    db_parameter_group_family: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    default_only: NotRequired[bool]
    list_supported_character_sets: NotRequired[bool]
    list_supported_timezones: NotRequired[bool]
