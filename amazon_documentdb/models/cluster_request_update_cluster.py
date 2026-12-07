from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterRequestUpdateCluster(SdkBaseModel):
    auth_type: Optional[str] = Field(default=UNSET, alias="authType")
    """The authentication type used to determine where to fetch the password used for accessing the elastic cluster.
    Valid types are PLAIN_TEXT or SECRET_ARN."""

    shard_capacity: Optional[int] = Field(default=UNSET, alias="shardCapacity")
    """The number of vCPUs assigned to each elastic cluster shard. Maximum is 64. Allowed values are 2, 4, 8, 16, 32,
    64."""

    shard_count: Optional[int] = Field(default=UNSET, alias="shardCount")
    """The number of shards assigned to the elastic cluster. Maximum is 32."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="vpcSecurityGroupIds")
    """A list of EC2 VPC security groups to associate with the elastic cluster."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The Amazon EC2 subnet IDs for the elastic cluster."""

    admin_user_password: Optional[str] = Field(default=UNSET, alias="adminUserPassword")
    """The password associated with the elastic cluster administrator. This password can contain any printable ASCII
    character except forward slash (/), double quote ("), or the "at" symbol (@). Constraints: Must contain from 8 to
    100 characters."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token for the elastic cluster."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi Default: a 30-minute window selected at random from an 8-hour block of time for each Amazon
    Web Services Region, occurring on a random day of the week. Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
    Constraints: Minimum 30-minute window."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="backupRetentionPeriod")
    """The number of days for which automatic snapshots are retained."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="preferredBackupWindow")
    """The daily time range during which automated backups are created if automated backups are enabled, as determined
    by the backupRetentionPeriod."""

    shard_instance_count: Optional[int] = Field(default=UNSET, alias="shardInstanceCount")
    """The number of replica instances applying to all shards in the elastic cluster. A shardInstanceCount value of 1
    means there is one writer instance, and any additional instances are replicas that can be used for reads and to
    improve availability."""


class ClusterRequestUpdateClusterDict(TypedDict):
    auth_type: NotRequired[str]
    shard_capacity: NotRequired[int]
    shard_count: NotRequired[int]
    vpc_security_group_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    admin_user_password: NotRequired[str]
    client_token: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    backup_retention_period: NotRequired[int]
    preferred_backup_window: NotRequired[str]
    shard_instance_count: NotRequired[int]
