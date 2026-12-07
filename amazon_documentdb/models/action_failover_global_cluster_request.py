from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionFailoverGlobalClusterRequest(SdkBaseModel):
    action: Literal["FailoverGlobalCluster"] = Field(default="FailoverGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier of the Amazon DocumentDB global cluster to apply this operation. The identifier is the unique key
    assigned by the user when the cluster is created. In other words, it's the name of the global cluster. Constraints:
    Must match the identifier of an existing global cluster. Minimum length of 1. Maximum length of 255. Pattern:
    [A-Za-z][0-9A-Za-z-:._]*"""

    target_db_cluster_identifier: str = Field(alias="TargetDbClusterIdentifier")
    """The identifier of the secondary Amazon DocumentDB cluster that you want to promote to the primary for the global
    cluster. Use the Amazon Resource Name (ARN) for the identifier so that Amazon DocumentDB can locate the cluster in
    its Amazon Web Services region. Constraints: Must match the identifier of an existing secondary cluster. Minimum
    length of 1. Maximum length of 255. Pattern: [A-Za-z][0-9A-Za-z-:._]*"""

    allow_data_loss: Optional[bool] = Field(default=UNSET, alias="AllowDataLoss")
    """Specifies whether to allow data loss for this global cluster operation. Allowing data loss triggers a global
    failover operation. If you don't specify AllowDataLoss, the global cluster operation defaults to a switchover.
    Constraints: Can't be specified together with the Switchover parameter."""

    switchover: Optional[bool] = Field(default=UNSET, alias="Switchover")
    """Specifies whether to switch over this global database cluster. Constraints: Can't be specified together with the
    AllowDataLoss parameter."""


class ActionFailoverGlobalClusterRequestDict(TypedDict):
    action: Literal["FailoverGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
    target_db_cluster_identifier: str
    allow_data_loss: NotRequired[bool]
    switchover: NotRequired[bool]
