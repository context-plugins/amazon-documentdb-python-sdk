from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteGlobalClusterRequest(SdkBaseModel):
    action: Literal["DeleteGlobalCluster"] = Field(default="DeleteGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The cluster identifier of the global cluster being deleted."""


class ActionDeleteGlobalClusterRequestDict(TypedDict):
    action: Literal["DeleteGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
