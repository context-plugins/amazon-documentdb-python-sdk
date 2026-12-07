from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.synchronization_status import SynchronizationStatusOrStr


class GlobalClusterMember(SdkBaseModel):
    db_cluster_arn: Optional[str] = Field(default=UNSET, alias="DBClusterArn")
    """The Amazon Resource Name (ARN) for each Amazon DocumentDB cluster."""

    readers: Optional[list[str]] = Field(default=UNSET, alias="Readers")
    """The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the Amazon DocumentDB global
    cluster."""

    is_writer: Optional[bool] = Field(default=UNSET, alias="IsWriter")
    """Specifies whether the Amazon DocumentDB cluster is the primary cluster (that is, has read-write capability) for
    the Amazon DocumentDB global cluster with which it is associated."""

    synchronization_status: Optional[SynchronizationStatusOrStr] = Field(default=UNSET, alias="SynchronizationStatus")
    """The status of synchronization of each Amazon DocumentDB cluster in the global cluster."""


class GlobalClusterMemberDict(TypedDict):
    db_cluster_arn: NotRequired[str]
    readers: NotRequired[list[str]]
    is_writer: NotRequired[bool]
    synchronization_status: NotRequired[SynchronizationStatusOrStr]
