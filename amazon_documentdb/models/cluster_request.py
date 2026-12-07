from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterRequest(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The name of the new elastic cluster. This parameter is stored as a lowercase string. Constraints: Must contain
    from 1 to 63 letters, numbers, or hyphens. The first character must be a letter. Cannot end with a hyphen or contain
    two consecutive hyphens. Example: my-cluster"""

    auth_type: str = Field(alias="authType")
    """The authentication type used to determine where to fetch the password used for accessing the elastic cluster.
    Valid types are PLAIN_TEXT or SECRET_ARN."""

    admin_user_name: str = Field(alias="adminUserName")
    """The name of the Amazon DocumentDB elastic clusters administrator. Constraints: Must be from 1 to 63 letters or
    numbers. The first character must be a letter. Cannot be a reserved word."""

    admin_user_password: str = Field(alias="adminUserPassword")
    """The password for the Amazon DocumentDB elastic clusters administrator. The password can contain any printable
    ASCII characters. Constraints: Must contain from 8 to 100 characters. Cannot contain a forward slash (/), double
    quote ("), or the "at" symbol (@)."""

    shard_capacity: int = Field(alias="shardCapacity")
    """The number of vCPUs assigned to each elastic cluster shard. Maximum is 64. Allowed values are 2, 4, 8, 16, 32,
    64."""

    shard_count: int = Field(alias="shardCount")
    """The number of shards assigned to the elastic cluster. Maximum is 32."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="vpcSecurityGroupIds")
    """A list of EC2 VPC security groups to associate with the new elastic cluster."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The Amazon EC2 subnet IDs for the new elastic cluster."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier to use to encrypt the new elastic cluster. The KMS key identifier is the Amazon Resource
    Name (ARN) for the KMS encryption key. If you are creating a cluster using the same Amazon account that owns this
    KMS encryption key, you can use the KMS key alias instead of the ARN as the KMS encryption key. If an encryption key
    is not specified, Amazon DocumentDB uses the default encryption key that KMS creates for your account. Your account
    has a different default encryption key for each Amazon Region."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token for the elastic cluster."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="preferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi Default: a 30-minute window selected at random from an 8-hour block of time for each Amazon
    Web Services Region, occurring on a random day of the week. Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
    Constraints: Minimum 30-minute window."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to be assigned to the new elastic cluster."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="backupRetentionPeriod")
    """The number of days for which automatic snapshots are retained."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="preferredBackupWindow")
    """The daily time range during which automated backups are created if automated backups are enabled, as determined
    by the backupRetentionPeriod."""

    shard_instance_count: Optional[int] = Field(default=UNSET, alias="shardInstanceCount")
    """The number of replica instances applying to all shards in the elastic cluster. A shardInstanceCount value of 1
    means there is one writer instance, and any additional instances are replicas that can be used for reads and to
    improve availability."""


class ClusterRequestDict(TypedDict):
    cluster_name: str
    auth_type: str
    admin_user_name: str
    admin_user_password: str
    shard_capacity: int
    shard_count: int
    vpc_security_group_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    kms_key_id: NotRequired[str]
    client_token: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    backup_retention_period: NotRequired[int]
    preferred_backup_window: NotRequired[str]
    shard_instance_count: NotRequired[int]
