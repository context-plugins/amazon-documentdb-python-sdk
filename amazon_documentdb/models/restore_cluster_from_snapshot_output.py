from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class RestoreClusterFromSnapshotOutput(SdkBaseModel):
    cluster: Cluster


class RestoreClusterFromSnapshotOutputDict(TypedDict):
    cluster: ClusterDict
