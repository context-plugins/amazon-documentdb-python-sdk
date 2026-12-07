from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot import DbClusterSnapshot, DbClusterSnapshotDict


class DbClusterSnapshotMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_cluster_snapshots: Optional[list[DbClusterSnapshot]] = Field(default=UNSET, alias="DBClusterSnapshots")
    """Provides a list of cluster snapshots."""


class DbClusterSnapshotMessageDict(TypedDict):
    marker: NotRequired[str]
    db_cluster_snapshots: NotRequired[list[DbClusterSnapshotDict]]
