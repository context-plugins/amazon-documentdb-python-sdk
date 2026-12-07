from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_subnet_group import DbSubnetGroup, DbSubnetGroupDict


class DbSubnetGroupMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_subnet_groups: Optional[list[DbSubnetGroup]] = Field(default=UNSET, alias="DBSubnetGroups")
    """Detailed information about one or more subnet groups."""


class DbSubnetGroupMessageDict(TypedDict):
    marker: NotRequired[str]
    db_subnet_groups: NotRequired[list[DbSubnetGroupDict]]
