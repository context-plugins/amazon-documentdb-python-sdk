from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot import DbClusterSnapshot, DbClusterSnapshotDict


class DeleteDbClusterSnapshotResult(SdkBaseModel):
    db_cluster_snapshot: Optional[DbClusterSnapshot] = Field(default=UNSET, alias="DBClusterSnapshot")


class DeleteDbClusterSnapshotResultDict(TypedDict):
    db_cluster_snapshot: NotRequired[DbClusterSnapshotDict]
