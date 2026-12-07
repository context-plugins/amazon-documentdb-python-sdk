from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSwitchoverGlobalClusterRequest(SdkBaseModel):
    action: Literal["SwitchoverGlobalCluster"] = Field(default="SwitchoverGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier of the Amazon DocumentDB global database cluster to switch over. The identifier is the unique key
    assigned by the user when the cluster is created. In other words, it's the name of the global cluster. This
    parameter isn’t case-sensitive. Constraints: Must match the identifier of an existing global cluster (Amazon
    DocumentDB global database). Minimum length of 1. Maximum length of 255. Pattern: [A-Za-z][0-9A-Za-z-:._]*"""

    target_db_cluster_identifier: str = Field(alias="TargetDbClusterIdentifier")
    """The identifier of the secondary Amazon DocumentDB cluster to promote to the new primary for the global database
    cluster. Use the Amazon Resource Name (ARN) for the identifier so that Amazon DocumentDB can locate the cluster in
    its Amazon Web Services region. Constraints: Must match the identifier of an existing secondary cluster. Minimum
    length of 1. Maximum length of 255. Pattern: [A-Za-z][0-9A-Za-z-:._]*"""


class ActionSwitchoverGlobalClusterRequestDict(TypedDict):
    action: Literal["SwitchoverGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
    target_db_cluster_identifier: str
