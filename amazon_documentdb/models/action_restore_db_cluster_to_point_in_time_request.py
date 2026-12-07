from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .serverless_v2_scaling_configuration import ServerlessV2ScalingConfiguration, ServerlessV2ScalingConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionRestoreDbClusterToPointInTimeRequest(SdkBaseModel):
    action: Literal["RestoreDBClusterToPointInTime"] = Field(default="RestoreDBClusterToPointInTime", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The name of the new cluster to be created. Constraints: Must contain from 1 to 63 letters, numbers, or hyphens.
    The first character must be a letter. Cannot end with a hyphen or contain two consecutive hyphens."""

    restore_type: Optional[str] = Field(default=UNSET, alias="RestoreType")
    """The type of restore to be performed. You can specify one of the following values: full-copy - The new DB cluster
    is restored as a full copy of the source DB cluster. copy-on-write - The new DB cluster is restored as a clone of
    the source DB cluster. Constraints: You can't specify copy-on-write if the engine version of the source DB cluster
    is earlier than 1.11. If you don't specify a RestoreType value, then the new DB cluster is restored as a full copy
    of the source DB cluster."""

    source_db_cluster_identifier: str = Field(alias="SourceDBClusterIdentifier")
    """The identifier of the source cluster from which to restore. Constraints: Must match the identifier of an existing
    DBCluster."""

    restore_to_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RestoreToTime")
    """The date and time to restore the cluster to. Valid values: A time in Universal Coordinated Time (UTC) format.
    Constraints: Must be before the latest restorable time for the instance. Must be specified if the
    UseLatestRestorableTime parameter is not provided. Cannot be specified if the UseLatestRestorableTime parameter is
    true. Cannot be specified if the RestoreType parameter is copy-on-write. Example: 2015-03-07T23:45:00Z"""

    use_latest_restorable_time: Optional[bool] = Field(default=UNSET, alias="UseLatestRestorableTime")
    """A value that is set to true to restore the cluster to the latest restorable backup time, and false otherwise.
    Default: false Constraints: Cannot be specified if the RestoreToTime parameter is provided."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number on which the new cluster accepts connections. Constraints: Must be a value from 1150 to 65535.
    Default: The default port for the engine."""

    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """The subnet group name to use for the new cluster. Constraints: If provided, must match the name of an existing
    DBSubnetGroup. Example: mySubnetgroup"""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """A list of VPC security groups that the new cluster belongs to."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the restored cluster."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key identifier to use when restoring an encrypted cluster from an encrypted cluster. The KMS key
    identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are restoring a cluster with the
    same Amazon Web Services account that owns the KMS encryption key used to encrypt the new cluster, then you can use
    the KMS key alias instead of the ARN for the KMS encryption key. You can restore to a new cluster and encrypt the
    new cluster with an KMS key that is different from the KMS key used to encrypt the source cluster. The new DB
    cluster is encrypted with the KMS key iden"""

    enable_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnableCloudwatchLogsExports")
    """A list of log types that must be enabled for exporting to Amazon CloudWatch Logs."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Specifies whether this cluster can be deleted. If DeletionProtection is enabled, the cluster cannot be deleted
    unless it is modified and DeletionProtection is disabled. DeletionProtection protects clusters from being
    accidentally deleted."""

    serverless_v2_scaling_configuration: Optional[ServerlessV2ScalingConfiguration] = Field(
        default=UNSET, alias="ServerlessV2ScalingConfiguration"
    )
    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The storage type to associate with the DB cluster. For information on storage types for Amazon DocumentDB
    clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide. Valid values for storage type
    - standard | iopt1 Default value is standard"""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The network type of the cluster. The network type is determined by the DBSubnetGroup specified for the cluster. A
    DBSubnetGroup can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (DUAL). For more information,
    see DocumentDB clusters in a VPC in the Amazon DocumentDB Developer Guide. Valid Values: IPV4 | DUAL"""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """Specifies whether to copy all tags from the restored DB cluster to snapshots of the restored DB cluster. The
    default is not to copy them."""


class ActionRestoreDbClusterToPointInTimeRequestDict(TypedDict):
    action: Literal["RestoreDBClusterToPointInTime"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
    restore_type: NotRequired[str]
    source_db_cluster_identifier: str
    restore_to_time: NotRequired[RFC3339DateTime]
    use_latest_restorable_time: NotRequired[bool]
    port: NotRequired[int]
    db_subnet_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    kms_key_id: NotRequired[str]
    enable_cloudwatch_logs_exports: NotRequired[list[str]]
    deletion_protection: NotRequired[bool]
    serverless_v2_scaling_configuration: NotRequired[ServerlessV2ScalingConfigurationDict]
    storage_type: NotRequired[str]
    network_type: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
