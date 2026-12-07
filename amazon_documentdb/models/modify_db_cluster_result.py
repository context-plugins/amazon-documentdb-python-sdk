from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster import DbCluster, DbClusterDict


class ModifyDbClusterResult(SdkBaseModel):
    db_cluster: Optional[DbCluster] = Field(default=UNSET, alias="DBCluster")


class ModifyDbClusterResultDict(TypedDict):
    db_cluster: NotRequired[DbClusterDict]
