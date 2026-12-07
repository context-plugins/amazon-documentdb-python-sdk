from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failover_state import FailoverState, FailoverStateDict
from .global_cluster_member import GlobalClusterMember, GlobalClusterMemberDict
from .tag_model import TagModel, TagModelDict


class GlobalCluster(SdkBaseModel):
    global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="GlobalClusterIdentifier")
    """Contains a user-supplied global cluster identifier. This identifier is the unique key that identifies a global
    cluster."""

    global_cluster_resource_id: Optional[str] = Field(default=UNSET, alias="GlobalClusterResourceId")
    """The Amazon Web Services RegionRegion-unique, immutable identifier for the global database cluster. This
    identifier is found in CloudTrail log entries whenever the KMS customer master key (CMK) for the cluster is
    accessed."""

    global_cluster_arn: Optional[str] = Field(default=UNSET, alias="GlobalClusterArn")
    """The Amazon Resource Name (ARN) for the global cluster."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies the current state of this global cluster."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The Amazon DocumentDB database engine used by the global cluster."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Indicates the database engine version."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The default database name within the new global cluster."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """The storage encryption setting for the global cluster."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """The deletion protection setting for the new global cluster."""

    global_cluster_members: Optional[list[GlobalClusterMember]] = Field(default=UNSET, alias="GlobalClusterMembers")
    """The list of cluster IDs for secondary clusters within the global cluster. Currently limited to one item."""

    failover_state: Optional[FailoverState] = Field(default=UNSET, alias="FailoverState")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """A list of global cluster tags."""


class GlobalClusterDict(TypedDict):
    global_cluster_identifier: NotRequired[str]
    global_cluster_resource_id: NotRequired[str]
    global_cluster_arn: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    database_name: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    deletion_protection: NotRequired[bool]
    global_cluster_members: NotRequired[list[GlobalClusterMemberDict]]
    failover_state: NotRequired[FailoverStateDict]
    tag_list: NotRequired[list[TagModelDict]]
