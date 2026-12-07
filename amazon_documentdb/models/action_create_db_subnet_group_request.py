from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateDbSubnetGroupRequest(SdkBaseModel):
    action: Literal["CreateDBSubnetGroup"] = Field(default="CreateDBSubnetGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_subnet_group_name: str = Field(alias="DBSubnetGroupName")
    """The name for the subnet group. This value is stored as a lowercase string. Constraints: Must contain no more than
    255 letters, numbers, periods, underscores, spaces, or hyphens. Must not be default. Example: mySubnetgroup"""

    db_subnet_group_description: str = Field(alias="DBSubnetGroupDescription")
    """The description for the subnet group."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The Amazon EC2 subnet IDs for the subnet group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the subnet group."""


class ActionCreateDbSubnetGroupRequestDict(TypedDict):
    action: Literal["CreateDBSubnetGroup"]
    version: Literal["2014-10-31"]
    db_subnet_group_name: str
    db_subnet_group_description: str
    subnet_ids: list[str]
    tags: NotRequired[list[TagModelDict]]
