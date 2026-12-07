from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster import Cluster, ClusterDict


class DeleteClusterOutput(SdkBaseModel):
    cluster: Cluster


class DeleteClusterOutputDict(TypedDict):
    cluster: ClusterDict
