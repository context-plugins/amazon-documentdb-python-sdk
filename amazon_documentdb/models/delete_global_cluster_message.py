from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGlobalClusterMessage(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The cluster identifier of the global cluster being deleted."""


class DeleteGlobalClusterMessageDict(TypedDict):
    global_cluster_identifier: str
