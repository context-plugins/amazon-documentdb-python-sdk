from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class GetClusterOutput(SdkBaseModel):
    cluster: Cluster


class GetClusterOutputDict(TypedDict):
    cluster: ClusterDict
