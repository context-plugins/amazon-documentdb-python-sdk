from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbClusterSnapshotMessage(SdkBaseModel):
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier of the cluster snapshot to delete. Constraints: Must be the name of an existing cluster snapshot
    in the available state."""


class DeleteDbClusterSnapshotMessageDict(TypedDict):
    db_cluster_snapshot_identifier: str
