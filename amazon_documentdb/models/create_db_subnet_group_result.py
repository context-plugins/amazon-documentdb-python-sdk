from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_subnet_group import DbSubnetGroup, DbSubnetGroupDict


class CreateDbSubnetGroupResult(SdkBaseModel):
    db_subnet_group: Optional[DbSubnetGroup] = Field(default=UNSET, alias="DBSubnetGroup")


class CreateDbSubnetGroupResultDict(TypedDict):
    db_subnet_group: NotRequired[DbSubnetGroupDict]
