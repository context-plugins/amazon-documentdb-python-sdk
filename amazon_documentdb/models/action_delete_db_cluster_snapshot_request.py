from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDbClusterSnapshotRequest(SdkBaseModel):
    action: Literal["DeleteDBClusterSnapshot"] = Field(default="DeleteDBClusterSnapshot", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier of the cluster snapshot to delete. Constraints: Must be the name of an existing cluster snapshot
    in the available state."""


class ActionDeleteDbClusterSnapshotRequestDict(TypedDict):
    action: Literal["DeleteDBClusterSnapshot"]
    version: Literal["2014-10-31"]
    db_cluster_snapshot_identifier: str
