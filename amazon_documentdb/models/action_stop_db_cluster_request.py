from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionStopDbClusterRequest(SdkBaseModel):
    action: Literal["StopDBCluster"] = Field(default="StopDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The identifier of the cluster to stop. Example: docdb-2019-05-28-15-24-52"""


class ActionStopDbClusterRequestDict(TypedDict):
    action: Literal["StopDBCluster"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
