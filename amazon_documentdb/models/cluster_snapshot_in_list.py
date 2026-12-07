from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClusterSnapshotInList(SdkBaseModel):
    snapshot_name: str = Field(alias="snapshotName")
    """The name of the elastic cluster snapshot."""

    snapshot_arn: str = Field(alias="snapshotArn")
    """The ARN identifier of the elastic cluster snapshot."""

    cluster_arn: str = Field(alias="clusterArn")
    """The ARN identifier of the elastic cluster."""

    status: str
    """The status of the elastic cluster snapshot."""

    snapshot_creation_time: str = Field(alias="snapshotCreationTime")
    """The time when the elastic cluster snapshot was created in Universal Coordinated Time (UTC)."""


class ClusterSnapshotInListDict(TypedDict):
    snapshot_name: str
    snapshot_arn: str
    cluster_arn: str
    status: str
    snapshot_creation_time: str
