from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_engine_version import DbEngineVersion, DbEngineVersionDict


class DbEngineVersionMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_engine_versions: Optional[list[DbEngineVersion]] = Field(default=UNSET, alias="DBEngineVersions")
    """Detailed information about one or more engine versions."""


class DbEngineVersionMessageDict(TypedDict):
    marker: NotRequired[str]
    db_engine_versions: NotRequired[list[DbEngineVersionDict]]
