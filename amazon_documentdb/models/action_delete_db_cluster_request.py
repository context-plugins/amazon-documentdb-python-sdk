from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteDbClusterRequest(SdkBaseModel):
    action: Literal["DeleteDBCluster"] = Field(default="DeleteDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The cluster identifier for the cluster to be deleted. This parameter isn't case sensitive. Constraints: Must
    match an existing DBClusterIdentifier."""

    skip_final_snapshot: Optional[bool] = Field(default=UNSET, alias="SkipFinalSnapshot")
    """Determines whether a final cluster snapshot is created before the cluster is deleted. If true is specified, no
    cluster snapshot is created. If false is specified, a cluster snapshot is created before the DB cluster is deleted.
    If SkipFinalSnapshot is false, you must specify a FinalDBSnapshotIdentifier parameter. Default: false"""

    final_db_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="FinalDBSnapshotIdentifier")
    """The cluster snapshot identifier of the new cluster snapshot created when SkipFinalSnapshot is set to false.
    Specifying this parameter and also setting the SkipFinalShapshot parameter to true results in an error. Constraints:
    Must be from 1 to 255 letters, numbers, or hyphens. The first character must be a letter. Cannot end with a hyphen
    or contain two consecutive hyphens."""


class ActionDeleteDbClusterRequestDict(TypedDict):
    action: Literal["DeleteDBCluster"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
    skip_final_snapshot: NotRequired[bool]
    final_db_snapshot_identifier: NotRequired[str]
