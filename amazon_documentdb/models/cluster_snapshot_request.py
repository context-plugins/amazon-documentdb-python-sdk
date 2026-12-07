from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterSnapshotRequest(SdkBaseModel):
    cluster_arn: str = Field(alias="clusterArn")
    """The ARN identifier of the elastic cluster of which you want to create a snapshot."""

    snapshot_name: str = Field(alias="snapshotName")
    """The name of the new elastic cluster snapshot."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to be assigned to the new elastic cluster snapshot."""


class ClusterSnapshotRequestDict(TypedDict):
    cluster_arn: str
    snapshot_name: str
    tags: NotRequired[dict[str, str]]
