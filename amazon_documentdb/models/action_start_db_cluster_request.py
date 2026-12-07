from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionStartDbClusterRequest(SdkBaseModel):
    action: Literal["StartDBCluster"] = Field(default="StartDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The identifier of the cluster to restart. Example: docdb-2019-05-28-15-24-52"""


class ActionStartDbClusterRequestDict(TypedDict):
    action: Literal["StartDBCluster"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
