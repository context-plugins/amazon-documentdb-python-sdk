from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveFromGlobalClusterMessage(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The cluster identifier to detach from the Amazon DocumentDB global cluster."""

    db_cluster_identifier: str = Field(alias="DbClusterIdentifier")
    """The Amazon Resource Name (ARN) identifying the cluster that was detached from the Amazon DocumentDB global
    cluster."""


class RemoveFromGlobalClusterMessageDict(TypedDict):
    global_cluster_identifier: str
    db_cluster_identifier: str
