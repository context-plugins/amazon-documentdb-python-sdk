from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloudwatch_logs_export_configuration import (
    CloudwatchLogsExportConfiguration,
    CloudwatchLogsExportConfigurationDict,
)
from .serverless_v2_scaling_configuration import ServerlessV2ScalingConfiguration, ServerlessV2ScalingConfigurationDict


class ActionModifyDbClusterRequest(SdkBaseModel):
    action: Literal["ModifyDBCluster"] = Field(default="ModifyDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The cluster identifier for the cluster that is being modified. This parameter is not case sensitive. Constraints:
    Must match the identifier of an existing DBCluster."""

    new_db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="NewDBClusterIdentifier")
    """The new cluster identifier for the cluster when renaming a cluster. This value is stored as a lowercase string.
    Constraints: Must contain from 1 to 63 letters, numbers, or hyphens. The first character must be a letter. Cannot
    end with a hyphen or contain two consecutive hyphens. Example: my-cluster2"""

    apply_immediately: Optional[bool] = Field(default=UNSET, alias="ApplyImmediately")
    """A value that specifies whether the changes in this request and any pending changes are asynchronously applied as
    soon as possible, regardless of the PreferredMaintenanceWindow setting for the cluster. If this parameter is set to
    false, changes to the cluster are applied during the next maintenance window. The ApplyImmediately parameter affects
    only the NewDBClusterIdentifier and MasterUserPassword values. If you set this parameter value to false, the changes
    to the NewDBClusterIdentifier and MasterUserPassword values are applied during the next maintenance window. All
    other changes are applied"""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """The number of days for which automated backups are retained. You must specify a minimum value of 1. Default: 1
    Constraints: Must be a value from 1 to 35."""

    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    """The name of the cluster parameter group to use for the cluster."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """A list of virtual private cloud (VPC) security groups that the cluster will belong to."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number on which the cluster accepts connections. Constraints: Must be a value from 1150 to 65535.
    Default: The same port as the original cluster."""

    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    """The password for the master database user. This password can contain any printable ASCII character except forward
    slash (/), double quote ("), or the "at" symbol (@). Constraints: Must contain from 8 to 100 characters."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="PreferredBackupWindow")
    """The daily time range during which automated backups are created if automated backups are enabled, using the
    BackupRetentionPeriod parameter. The default is a 30-minute window selected at random from an 8-hour block of time
    for each Amazon Web Services Region. Constraints: Must be in the format hh24:mi-hh24:mi. Must be in Universal
    Coordinated Time (UTC). Must not conflict with the preferred maintenance window. Must be at least 30 minutes."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi The default is a 30-minute window selected at random from an 8-hour block of time for each
    Amazon Web Services Region, occurring on a random day of the week. Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
    Constraints: Minimum 30-minute window."""

    cloudwatch_logs_export_configuration: Optional[CloudwatchLogsExportConfiguration] = Field(
        default=UNSET, alias="CloudwatchLogsExportConfiguration"
    )
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the database engine to which you want to upgrade. Changing this parameter results in an
    outage. The change is applied during the next maintenance window unless ApplyImmediately is enabled. To list all of
    the available engine versions for Amazon DocumentDB use the following command: aws docdb describe-db-engine-versions
    --engine docdb --query "DBEngineVersions[].EngineVersion"
    """

    allow_major_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AllowMajorVersionUpgrade")
    """A value that indicates whether major version upgrades are allowed. Constraints: You must allow major version
    upgrades when specifying a value for the EngineVersion parameter that is a different major version than the
    cluster's current version. Since some parameters are version specific, changing them requires executing a new
    ModifyDBCluster API call after the in-place MVU completes. Performing an MVU directly impacts the following
    parameters: MasterUserPassword NewDBClusterIdentifier VpcSecurityGroupIds Port"""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Specifies whether this cluster can be deleted. If DeletionProtection is enabled, the cluster cannot be deleted
    unless it is modified and DeletionProtection is disabled. DeletionProtection protects clusters from being
    accidentally deleted."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The storage type to associate with the DB cluster. For information on storage types for Amazon DocumentDB
    clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide. Valid values for storage type
    - standard | iopt1 Default value is standard"""

    serverless_v2_scaling_configuration: Optional[ServerlessV2ScalingConfiguration] = Field(
        default=UNSET, alias="ServerlessV2ScalingConfiguration"
    )
    manage_master_user_password: Optional[bool] = Field(default=UNSET, alias="ManageMasterUserPassword")
    """Specifies whether to manage the master user password with Amazon Web Services Secrets Manager. If the cluster
    doesn't manage the master user password with Amazon Web Services Secrets Manager, you can turn on this management.
    In this case, you can't specify MasterUserPassword. If the cluster already manages the master user password with
    Amazon Web Services Secrets Manager, and you specify that the master user password is not managed with Amazon Web
    Services Secrets Manager, then you must specify MasterUserPassword. In this case, Amazon DocumentDB deletes the
    secret and uses the new password for"""

    master_user_secret_kms_key_id: Optional[str] = Field(default=UNSET, alias="MasterUserSecretKmsKeyId")
    """The Amazon Web Services KMS key identifier to encrypt a secret that is automatically generated and managed in
    Amazon Web Services Secrets Manager. This setting is valid only if both of the following conditions are met: The
    cluster doesn't manage the master user password in Amazon Web Services Secrets Manager. If the cluster already
    manages the master user password in Amazon Web Services Secrets Manager, you can't change the KMS key that is used
    to encrypt the secret. You are enabling ManageMasterUserPassword to manage the master user password in Amazon Web
    Services Secrets Manager. If you are"""

    rotate_master_user_password: Optional[bool] = Field(default=UNSET, alias="RotateMasterUserPassword")
    """Specifies whether to rotate the secret managed by Amazon Web Services Secrets Manager for the master user
    password. This setting is valid only if the master user password is managed by Amazon DocumentDB in Amazon Web
    Services Secrets Manager for the cluster. The secret value contains the updated password. Constraint: You must apply
    the change immediately when rotating the master user password."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The network type of the cluster. The network type is determined by the DBSubnetGroup specified for the cluster. A
    DBSubnetGroup can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (DUAL). For more information,
    see DocumentDB clusters in a VPC in the Amazon DocumentDB Developer Guide. Valid Values: IPV4 | DUAL"""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy
    them."""


class ActionModifyDbClusterRequestDict(TypedDict):
    action: Literal["ModifyDBCluster"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
    new_db_cluster_identifier: NotRequired[str]
    apply_immediately: NotRequired[bool]
    backup_retention_period: NotRequired[int]
    db_cluster_parameter_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    port: NotRequired[int]
    master_user_password: NotRequired[str]
    preferred_backup_window: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    cloudwatch_logs_export_configuration: NotRequired[CloudwatchLogsExportConfigurationDict]
    engine_version: NotRequired[str]
    allow_major_version_upgrade: NotRequired[bool]
    deletion_protection: NotRequired[bool]
    storage_type: NotRequired[str]
    serverless_v2_scaling_configuration: NotRequired[ServerlessV2ScalingConfigurationDict]
    manage_master_user_password: NotRequired[bool]
    master_user_secret_kms_key_id: NotRequired[str]
    rotate_master_user_password: NotRequired[bool]
    network_type: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
