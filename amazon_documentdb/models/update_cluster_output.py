from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class UpdateClusterOutput(SdkBaseModel):
    cluster: Cluster


class UpdateClusterOutputDict(TypedDict):
    cluster: ClusterDict
