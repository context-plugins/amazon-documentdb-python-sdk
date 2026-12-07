from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_snapshot_in_list import ClusterSnapshotInList, ClusterSnapshotInListDict


class ListClusterSnapshotsOutput(SdkBaseModel):
    snapshots: Optional[list[ClusterSnapshotInList]] = UNSET
    """A list of snapshots for a specified elastic cluster."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token provided by a previous request. If this parameter is specified, the response includes only
    records beyond this token, up to the value specified by max-results. If there is no more data in the responce, the
    nextToken will not be returned."""


class ListClusterSnapshotsOutputDict(TypedDict):
    snapshots: NotRequired[list[ClusterSnapshotInListDict]]
    next_token: NotRequired[str]
