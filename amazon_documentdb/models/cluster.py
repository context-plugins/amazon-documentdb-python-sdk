from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .shard import Shard, ShardDict


class Cluster(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The name of the elastic cluster."""

    cluster_arn: str = Field(alias="clusterArn")
    """The ARN identifier of the elastic cluster."""

    status: str
    """The status of the elastic cluster."""

    cluster_endpoint: str = Field(alias="clusterEndpoint")
    """The URL used to connect to the elastic cluster."""

    create_time: str = Field(alias="createTime")
    """The time when the elastic cluster was created in Universal Coordinated Time (UTC)."""

    admin_user_name: str = Field(alias="adminUserName")
    """The name of the elastic cluster administrator."""

    auth_type: str = Field(alias="authType")
    """The authentication type for the elastic cluster."""

    shard_capacity: int = Field(alias="shardCapacity")
    """The number of vCPUs assigned to each elastic cluster shard. Maximum is 64. Allowed values are 2, 4, 8, 16, 32,
    64."""

    shard_count: int = Field(alias="shardCount")
    """The number of shards assigned to the elastic cluster. Maximum is 32."""

    vpc_security_group_ids: list[str] = Field(alias="vpcSecurityGroupIds")
    """A list of EC2 VPC security groups associated with thie elastic cluster."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The Amazon EC2 subnet IDs for the elastic cluster."""

    preferred_maintenance_window: str = Field(alias="preferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi"""

    kms_key_id: str = Field(alias="kmsKeyId")
    """The KMS key identifier to use to encrypt the elastic cluster."""

    shards: Optional[list[Shard]] = UNSET
    """The total number of shards in the cluster."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="backupRetentionPeriod")
    """The number of days for which automatic snapshots are retained."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="preferredBackupWindow")
    """The daily time range during which automated backups are created if automated backups are enabled, as determined
    by backupRetentionPeriod."""

    shard_instance_count: Optional[int] = Field(default=UNSET, alias="shardInstanceCount")
    """The number of replica instances applying to all shards in the cluster. A shardInstanceCount value of 1 means
    there is one writer instance, and any additional instances are replicas that can be used for reads and to improve
    availability."""


class ClusterDict(TypedDict):
    cluster_name: str
    cluster_arn: str
    status: str
    cluster_endpoint: str
    create_time: str
    admin_user_name: str
    auth_type: str
    shard_capacity: int
    shard_count: int
    vpc_security_group_ids: list[str]
    subnet_ids: list[str]
    preferred_maintenance_window: str
    kms_key_id: str
    shards: NotRequired[list[ShardDict]]
    backup_retention_period: NotRequired[int]
    preferred_backup_window: NotRequired[str]
    shard_instance_count: NotRequired[int]
