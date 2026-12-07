from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster import DbCluster, DbClusterDict


class DbClusterMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_clusters: Optional[list[DbCluster]] = Field(default=UNSET, alias="DBClusters")
    """A list of clusters."""


class DbClusterMessageDict(TypedDict):
    marker: NotRequired[str]
    db_clusters: NotRequired[list[DbClusterDict]]
