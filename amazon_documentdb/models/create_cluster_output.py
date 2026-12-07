from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class CreateClusterOutput(SdkBaseModel):
    cluster: Cluster


class CreateClusterOutputDict(TypedDict):
    cluster: ClusterDict
