from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_v2_scaling_configuration import ServerlessV2ScalingConfiguration, ServerlessV2ScalingConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionCreateDbClusterRequest(SdkBaseModel):
    action: Literal["CreateDBCluster"] = Field(default="CreateDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """A list of Amazon EC2 Availability Zones that instances in the cluster can be created in."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """The number of days for which automated backups are retained. You must specify a minimum value of 1. Default: 1
    Constraints: Must be a value from 1 to 35."""

    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The cluster identifier. This parameter is stored as a lowercase string. Constraints: Must contain from 1 to 63
    letters, numbers, or hyphens. The first character must be a letter. Cannot end with a hyphen or contain two
    consecutive hyphens. Example: my-cluster"""

    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    """The name of the cluster parameter group to associate with this cluster."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """A list of EC2 VPC security groups to associate with this cluster."""

    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """A subnet group to associate with this cluster. Constraints: Must match the name of an existing DBSubnetGroup.
    Must not be default. Example: mySubnetgroup"""

    engine: str = Field(alias="Engine")
    """The name of the database engine to be used for this cluster. Valid values: docdb"""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the database engine to use. The --engine-version will default to the latest major engine
    version. For production workloads, we recommend explicitly declaring this parameter with the intended major engine
    version."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number on which the instances in the cluster accept connections."""

    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    """The name of the master user for the cluster. Constraints: Must be from 1 to 63 letters or numbers. The first
    character must be a letter. Cannot be a reserved word for the chosen database engine."""

    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    """The password for the master database user. This password can contain any printable ASCII character except forward
    slash (/), double quote ("), or the "at" symbol (@). Constraints: Must contain from 8 to 100 characters."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="PreferredBackupWindow")
    """The daily time range during which automated backups are created if automated backups are enabled using the
    BackupRetentionPeriod parameter. The default is a 30-minute window selected at random from an 8-hour block of time
    for each Amazon Web Services Region. Constraints: Must be in the format hh24:mi-hh24:mi. Must be in Universal
    Coordinated Time (UTC). Must not conflict with the preferred maintenance window. Must be at least 30 minutes."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi The default is a 30-minute window selected at random from an 8-hour block of time for each
    Amazon Web Services Region, occurring on a random day of the week. Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
    Constraints: Minimum 30-minute window."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the cluster."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Specifies whether the cluster is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key identifier for an encrypted cluster. The KMS key identifier is the Amazon Resource Name (ARN) for the
    KMS encryption key. If you are creating a cluster using the same Amazon Web Services account that owns the KMS
    encryption key that is used to encrypt the new cluster, you can use the KMS key alias instead of the ARN for the KMS
    encryption key. If an encryption key is not specified in KmsKeyId: If the StorageEncrypted parameter is true, Amazon
    DocumentDB uses your default encryption key. KMS creates the default encryption key for your Amazon Web Services
    account. Your Amazon Web Ser"""

    pre_signed_url: Optional[str] = Field(default=UNSET, alias="PreSignedUrl")
    """Not currently supported."""

    enable_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnableCloudwatchLogsExports")
    """A list of log types that need to be enabled for exporting to Amazon CloudWatch Logs. You can enable audit logs or
    profiler logs. For more information, see Auditing Amazon DocumentDB Events and Profiling Amazon DocumentDB
    Operations."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Specifies whether this cluster can be deleted. If DeletionProtection is enabled, the cluster cannot be deleted
    unless it is modified and DeletionProtection is disabled. DeletionProtection protects clusters from being
    accidentally deleted."""

    global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="GlobalClusterIdentifier")
    """The cluster identifier of the new global cluster."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The storage type to associate with the DB cluster. For information on storage types for Amazon DocumentDB
    clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide. Valid values for storage type
    - standard | iopt1 Default value is standard When you create an Amazon DocumentDB cluster with the storage type set
    to iopt1, the storage type is returned in the response. The storage type isn't returned when you set it to
    standard."""

    serverless_v2_scaling_configuration: Optional[ServerlessV2ScalingConfiguration] = Field(
        default=UNSET, alias="ServerlessV2ScalingConfiguration"
    )
    manage_master_user_password: Optional[bool] = Field(default=UNSET, alias="ManageMasterUserPassword")
    """Specifies whether to manage the master user password with Amazon Web Services Secrets Manager. Constraint: You
    can't manage the master user password with Amazon Web Services Secrets Manager if MasterUserPassword is
    specified."""

    master_user_secret_kms_key_id: Optional[str] = Field(default=UNSET, alias="MasterUserSecretKmsKeyId")
    """The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in
    Amazon Web Services Secrets Manager. This setting is valid only if the master user password is managed by Amazon
    DocumentDB in Amazon Web Services Secrets Manager for the DB cluster. The Amazon Web Services KMS key identifier is
    the key ARN, key ID, alias ARN, or alias name for the KMS key. To use a KMS key in a different Amazon Web Services
    account, specify the key ARN or alias ARN. If you don't specify MasterUserSecretKmsKeyId, then the
    aws/secretsmanager KMS key is used to encrypt t"""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The network type of the cluster. The network type is determined by the DBSubnetGroup specified for the cluster. A
    DBSubnetGroup can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (DUAL). For more information,
    see DocumentDB clusters in a VPC in the Amazon DocumentDB Developer Guide. Valid Values: IPV4 | DUAL"""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy
    them."""


class ActionCreateDbClusterRequestDict(TypedDict):
    action: Literal["CreateDBCluster"]
    version: Literal["2014-10-31"]
    availability_zones: NotRequired[list[str]]
    backup_retention_period: NotRequired[int]
    db_cluster_identifier: str
    db_cluster_parameter_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    db_subnet_group_name: NotRequired[str]
    engine: str
    engine_version: NotRequired[str]
    port: NotRequired[int]
    master_username: NotRequired[str]
    master_user_password: NotRequired[str]
    preferred_backup_window: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    pre_signed_url: NotRequired[str]
    enable_cloudwatch_logs_exports: NotRequired[list[str]]
    deletion_protection: NotRequired[bool]
    global_cluster_identifier: NotRequired[str]
    storage_type: NotRequired[str]
    serverless_v2_scaling_configuration: NotRequired[ServerlessV2ScalingConfigurationDict]
    manage_master_user_password: NotRequired[bool]
    master_user_secret_kms_key_id: NotRequired[str]
    network_type: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
