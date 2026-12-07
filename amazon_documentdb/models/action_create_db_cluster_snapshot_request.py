from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateDbClusterSnapshotRequest(SdkBaseModel):
    action: Literal["CreateDBClusterSnapshot"] = Field(default="CreateDBClusterSnapshot", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier of the cluster snapshot. This parameter is stored as a lowercase string. Constraints: Must contain
    from 1 to 63 letters, numbers, or hyphens. The first character must be a letter. Cannot end with a hyphen or contain
    two consecutive hyphens. Example: my-cluster-snapshot1"""

    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The identifier of the cluster to create a snapshot for. This parameter is not case sensitive. Constraints: Must
    match the identifier of an existing DBCluster. Example: my-cluster"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the cluster snapshot."""


class ActionCreateDbClusterSnapshotRequestDict(TypedDict):
    action: Literal["CreateDBClusterSnapshot"]
    version: Literal["2014-10-31"]
    db_cluster_snapshot_identifier: str
    db_cluster_identifier: str
    tags: NotRequired[list[TagModelDict]]
