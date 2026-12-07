from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class StartClusterOutput(SdkBaseModel):
    cluster: Cluster


class StartClusterOutputDict(TypedDict):
    cluster: ClusterDict
