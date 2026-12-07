from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class StopClusterOutput(SdkBaseModel):
    cluster: Cluster


class StopClusterOutputDict(TypedDict):
    cluster: ClusterDict
