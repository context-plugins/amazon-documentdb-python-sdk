from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_cluster import GlobalCluster, GlobalClusterDict


class GlobalClustersMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    global_clusters: Optional[list[GlobalCluster]] = Field(default=UNSET, alias="GlobalClusters")


class GlobalClustersMessageDict(TypedDict):
    marker: NotRequired[str]
    global_clusters: NotRequired[list[GlobalClusterDict]]
