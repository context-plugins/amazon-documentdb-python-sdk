from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster_snapshot import ClusterSnapshot, ClusterSnapshotDict


class CreateClusterSnapshotOutput(SdkBaseModel):
    snapshot: ClusterSnapshot


class CreateClusterSnapshotOutputDict(TypedDict):
    snapshot: ClusterSnapshotDict
