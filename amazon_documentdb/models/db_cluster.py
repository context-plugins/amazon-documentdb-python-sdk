from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cluster_master_user_secret import ClusterMasterUserSecret, ClusterMasterUserSecretDict
from .db_cluster_member import DbClusterMember, DbClusterMemberDict
from .db_cluster_role import DbClusterRole, DbClusterRoleDict
from .serverless_v2_scaling_configuration_info import (
    ServerlessV2ScalingConfigurationInfo,
    ServerlessV2ScalingConfigurationInfoDict,
)
from .vpc_security_group_membership import VpcSecurityGroupMembership, VpcSecurityGroupMembershipDict


class DbCluster(SdkBaseModel):
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """Provides the list of Amazon EC2 Availability Zones that instances in the cluster can be created in."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """Specifies the number of days for which automatic snapshots are retained."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """Contains a user-supplied cluster identifier. This identifier is the unique key that identifies a cluster."""

    db_cluster_parameter_group: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroup")
    """Specifies the name of the cluster parameter group for the cluster."""

    db_subnet_group: Optional[str] = Field(default=UNSET, alias="DBSubnetGroup")
    """Specifies information on the subnet group that is associated with the cluster, including the name, description,
    and subnets in the subnet group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies the current state of this cluster."""

    percent_progress: Optional[str] = Field(default=UNSET, alias="PercentProgress")
    """Specifies the progress of the operation as a percentage."""

    earliest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EarliestRestorableTime")
    """The earliest time to which a database can be restored with point-in-time restore."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """Specifies the connection endpoint for the primary instance of the cluster."""

    reader_endpoint: Optional[str] = Field(default=UNSET, alias="ReaderEndpoint")
    """The reader endpoint for the cluster. The reader endpoint for a cluster load balances connections across the
    Amazon DocumentDB replicas that are available in a cluster. As clients request new connections to the reader
    endpoint, Amazon DocumentDB distributes the connection requests among the Amazon DocumentDB replicas in the cluster.
    This functionality can help balance your read workload across multiple Amazon DocumentDB replicas in your cluster.
    If a failover occurs, and the Amazon DocumentDB replica that you are connected to is promoted to be the primary
    instance, your connection is dropped. T"""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the cluster has instances in multiple Availability Zones."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Provides the name of the database engine to be used for this cluster."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Indicates the database engine version."""

    latest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestRestorableTime")
    """Specifies the latest time to which a database can be restored with point-in-time restore."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Specifies the port that the database engine is listening on."""

    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    """Contains the master user name for the cluster."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="PreferredBackupWindow")
    """Specifies the daily time range during which automated backups are created if automated backups are enabled, as
    determined by the BackupRetentionPeriod."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time
    (UTC)."""

    replication_source_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationSourceIdentifier")
    """Contains the identifier of the source cluster if this cluster is a secondary cluster."""

    read_replica_identifiers: Optional[list[str]] = Field(default=UNSET, alias="ReadReplicaIdentifiers")
    """Contains one or more identifiers of the secondary clusters that are associated with this cluster."""

    db_cluster_members: Optional[list[DbClusterMember]] = Field(default=UNSET, alias="DBClusterMembers")
    """Provides the list of instances that make up the cluster."""

    vpc_security_groups: Optional[list[VpcSecurityGroupMembership]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """Provides a list of virtual private cloud (VPC) security groups that the cluster belongs to."""

    hosted_zone_id: Optional[str] = Field(default=UNSET, alias="HostedZoneId")
    """Specifies the ID that Amazon Route 53 assigns when you create a hosted zone."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Specifies whether the cluster is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """If StorageEncrypted is true, the KMS key identifier for the encrypted cluster."""

    db_cluster_resource_id: Optional[str] = Field(default=UNSET, alias="DbClusterResourceId")
    """The Amazon Web Services Region-unique, immutable identifier for the cluster. This identifier is found in
    CloudTrail log entries whenever the KMS key for the cluster is accessed."""

    db_cluster_arn: Optional[str] = Field(default=UNSET, alias="DBClusterArn")
    """The Amazon Resource Name (ARN) for the cluster."""

    associated_roles: Optional[list[DbClusterRole]] = Field(default=UNSET, alias="AssociatedRoles")
    """Provides a list of the Identity and Access Management (IAM) roles that are associated with the cluster. (IAM)
    roles that are associated with a cluster grant permission for the cluster to access other Amazon Web Services
    services on your behalf."""

    clone_group_id: Optional[str] = Field(default=UNSET, alias="CloneGroupId")
    """Identifies the clone group to which the DB cluster is associated."""

    cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ClusterCreateTime")
    """Specifies the time when the cluster was created, in Universal Coordinated Time (UTC)."""

    enabled_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnabledCloudwatchLogsExports")
    """A list of log types that this cluster is configured to export to Amazon CloudWatch Logs."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Specifies whether this cluster can be deleted. If DeletionProtection is enabled, the cluster cannot be deleted
    unless it is modified and DeletionProtection is disabled. DeletionProtection protects clusters from being
    accidentally deleted."""

    io_optimized_next_allowed_modification_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="IOOptimizedNextAllowedModificationTime"
    )
    """The next time you can modify the Amazon DocumentDB cluster to use the iopt1 storage type."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Storage type associated with your cluster For information on storage types for Amazon DocumentDB clusters, see
    Cluster storage configurations in the Amazon DocumentDB Developer Guide. Valid values for storage type - standard |
    iopt1 Default value is standard"""

    serverless_v2_scaling_configuration: Optional[ServerlessV2ScalingConfigurationInfo] = Field(
        default=UNSET, alias="ServerlessV2ScalingConfiguration"
    )
    serverless_v2_platform_version: Optional[str] = Field(default=UNSET, alias="ServerlessV2PlatformVersion")
    """The version of the Amazon DocumentDB Serverless platform used by the cluster."""

    master_user_secret: Optional[ClusterMasterUserSecret] = Field(default=UNSET, alias="MasterUserSecret")
    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The network type of the cluster. The network type is determined by the DBSubnetGroup specified for the cluster. A
    DBSubnetGroup can support only the IPv4 protocol or the IPv4 and the IPv6 protocols (DUAL). For more information,
    see DocumentDB clusters in a VPC in the Amazon DocumentDB Developer Guide. Valid Values: IPV4 | DUAL"""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """Specifies whether to copy all tags from the DB cluster to snapshots of the DB cluster. The default is not to copy
    them."""


class DbClusterDict(TypedDict):
    availability_zones: NotRequired[list[str]]
    backup_retention_period: NotRequired[int]
    db_cluster_identifier: NotRequired[str]
    db_cluster_parameter_group: NotRequired[str]
    db_subnet_group: NotRequired[str]
    status: NotRequired[str]
    percent_progress: NotRequired[str]
    earliest_restorable_time: NotRequired[RFC3339DateTime]
    endpoint: NotRequired[str]
    reader_endpoint: NotRequired[str]
    multi_az: NotRequired[bool]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    latest_restorable_time: NotRequired[RFC3339DateTime]
    port: NotRequired[int]
    master_username: NotRequired[str]
    preferred_backup_window: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    replication_source_identifier: NotRequired[str]
    read_replica_identifiers: NotRequired[list[str]]
    db_cluster_members: NotRequired[list[DbClusterMemberDict]]
    vpc_security_groups: NotRequired[list[VpcSecurityGroupMembershipDict]]
    hosted_zone_id: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    db_cluster_resource_id: NotRequired[str]
    db_cluster_arn: NotRequired[str]
    associated_roles: NotRequired[list[DbClusterRoleDict]]
    clone_group_id: NotRequired[str]
    cluster_create_time: NotRequired[RFC3339DateTime]
    enabled_cloudwatch_logs_exports: NotRequired[list[str]]
    deletion_protection: NotRequired[bool]
    io_optimized_next_allowed_modification_time: NotRequired[RFC3339DateTime]
    storage_type: NotRequired[str]
    serverless_v2_scaling_configuration: NotRequired[ServerlessV2ScalingConfigurationInfoDict]
    serverless_v2_platform_version: NotRequired[str]
    master_user_secret: NotRequired[ClusterMasterUserSecretDict]
    network_type: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
