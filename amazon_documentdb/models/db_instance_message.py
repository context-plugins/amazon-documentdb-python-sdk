from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_instance import DbInstance, DbInstanceDict


class DbInstanceMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_instances: Optional[list[DbInstance]] = Field(default=UNSET, alias="DBInstances")
    """Detailed information about one or more instances."""


class DbInstanceMessageDict(TypedDict):
    marker: NotRequired[str]
    db_instances: NotRequired[list[DbInstanceDict]]
