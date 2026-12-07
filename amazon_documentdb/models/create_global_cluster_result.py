from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_cluster import GlobalCluster, GlobalClusterDict


class CreateGlobalClusterResult(SdkBaseModel):
    global_cluster: Optional[GlobalCluster] = Field(default=UNSET, alias="GlobalCluster")


class CreateGlobalClusterResultDict(TypedDict):
    global_cluster: NotRequired[GlobalClusterDict]
