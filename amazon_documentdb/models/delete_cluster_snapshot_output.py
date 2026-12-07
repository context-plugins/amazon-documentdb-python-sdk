from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster_snapshot import ClusterSnapshot, ClusterSnapshotDict


class DeleteClusterSnapshotOutput(SdkBaseModel):
    snapshot: ClusterSnapshot


class DeleteClusterSnapshotOutputDict(TypedDict):
    snapshot: ClusterSnapshotDict
