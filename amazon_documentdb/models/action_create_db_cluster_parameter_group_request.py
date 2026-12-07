from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateDbClusterParameterGroupRequest(SdkBaseModel):
    action: Literal["CreateDBClusterParameterGroup"] = Field(default="CreateDBClusterParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the cluster parameter group. Constraints: Must not match the name of an existing
    DBClusterParameterGroup. This value is stored as a lowercase string."""

    db_parameter_group_family: str = Field(alias="DBParameterGroupFamily")
    """The cluster parameter group family name."""

    description: str = Field(alias="Description")
    """The description for the cluster parameter group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the cluster parameter group."""


class ActionCreateDbClusterParameterGroupRequestDict(TypedDict):
    action: Literal["CreateDBClusterParameterGroup"]
    version: Literal["2014-10-31"]
    db_cluster_parameter_group_name: str
    db_parameter_group_family: str
    description: str
    tags: NotRequired[list[TagModelDict]]
