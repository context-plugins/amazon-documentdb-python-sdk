from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster import DbCluster, DbClusterDict


class CreateDbClusterResult(SdkBaseModel):
    db_cluster: Optional[DbCluster] = Field(default=UNSET, alias="DBCluster")


class CreateDbClusterResultDict(TypedDict):
    db_cluster: NotRequired[DbClusterDict]
