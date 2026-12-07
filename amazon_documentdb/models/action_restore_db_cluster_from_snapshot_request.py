from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_v2_scaling_configuration import ServerlessV2ScalingConfiguration, ServerlessV2ScalingConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionRestoreDbClusterFromSnapshotRequest(SdkBaseModel):
    action: Literal["RestoreDBClusterFromSnapshot"] = Field(default="RestoreDBClusterFromSnapshot", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """Provides the list of Amazon EC2 Availability Zones that instances in the restored DB cluster can be created
    in."""

    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The name of the cluster to create from the snapshot or cluster snapshot. This parameter isn't case sensitive.
    Constraints: Must contain from 1 to 63 letters, numbers, or hyphens. The first character must be a letter. Cannot
    end with a hyphen or contain two consecutive hyphens. Example: my-snapshot-id"""

    snapshot_identifier: str = Field(alias="SnapshotIdentifier")
    """The identifier for the snapshot or cluster snapshot to restore from. You can use either the name or the Amazon
    Resource Name (ARN) to specify a cluster snapshot. However, you can use only the ARN to specify a snapshot.
    Constraints: Must match the identifier of an existing snapshot."""

    engine: str = Field(alias="Engine")
    """The database engine to use for the new cluster. Default: The same as source. Constraint: Must be compatible with
    the engine of the source."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the database engine to use for the new cluster."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number on which the new cluster accepts connections. Constraints: Must be a value from 1150 to 65535.
    Default: The same port as the original cluster."""

    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """The name of the subnet group to use for the new cluster. Constraints: If provided, must match the name of an
    existing DBSubnetGroup. Example: mySubnetgroup"""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    """A list of virtual private cloud (VPC) security groups that the new cluster will belong to."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the restored cluster."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key identifier to use when restoring an encrypted cluster from a DB snapshot or cluster snapshot. The KMS
    key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are restoring a cluster with the
    same Amazon Web Services account that owns the KMS encryption key used to encrypt the new cluster, then you can use
    the KMS key alias instead of the ARN for the KMS encryption key. If you do not specify a value for the KmsKeyId
    parameter, then the following occurs: If the snapshot or cluster snapshot in SnapshotIdentifier is encrypted, then
    the restored cluster is en"""

    enable_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnableCloudwatchLogsExports")
    """A list of log types that must be enabled for exporting to Amazon CloudWatch Logs."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Specifies whether this cluster can be deleted. If DeletionProtection is enabled, the cluster cannot be deleted
    unless it is modified and DeletionProtection is disabled. DeletionProtection protects clusters from being
    accidentally deleted."""

    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group to associate with this DB cluster. Type: String. Required: No. If this
    argument is omitted, the default DB cluster parameter group is used. If supplied, must match the name of an existing
    default DB cluster parameter group. The string must consist of from 1 to 255 letters, numbers or hyphens. Its first
    character must be a letter, and it cannot end with a hyphen or contain two consecutive hyphens."""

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


class ActionRestoreDbClusterFromSnapshotRequestDict(TypedDict):
    action: Literal["RestoreDBClusterFromSnapshot"]
    version: Literal["2014-10-31"]
    availability_zones: NotRequired[list[str]]
    db_cluster_identifier: str
    snapshot_identifier: str
    engine: str
    engine_version: NotRequired[str]
    port: NotRequired[int]
    db_subnet_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    kms_key_id: NotRequired[str]
    enable_cloudwatch_logs_exports: NotRequired[list[str]]
    deletion_protection: NotRequired[bool]
    db_cluster_parameter_group_name: NotRequired[str]
    serverless_v2_scaling_configuration: NotRequired[ServerlessV2ScalingConfigurationDict]
    storage_type: NotRequired[str]
    network_type: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
