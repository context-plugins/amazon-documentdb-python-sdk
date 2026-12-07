from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DbClusterSnapshot(SdkBaseModel):
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """Provides the list of Amazon EC2 Availability Zones that instances in the cluster snapshot can be restored in."""

    db_cluster_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotIdentifier")
    """Specifies the identifier for the cluster snapshot."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """Specifies the cluster identifier of the cluster that this cluster snapshot was created from."""

    snapshot_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SnapshotCreateTime")
    """Provides the time when the snapshot was taken, in UTC."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Specifies the name of the database engine."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies the status of this cluster snapshot."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Specifies the port that the cluster was listening on at the time of the snapshot."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Provides the virtual private cloud (VPC) ID that is associated with the cluster snapshot."""

    cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ClusterCreateTime")
    """Specifies the time when the cluster was created, in Universal Coordinated Time (UTC)."""

    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    """Provides the master user name for the cluster snapshot."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Provides the version of the database engine for this cluster snapshot."""

    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    """Provides the type of the cluster snapshot."""

    percent_progress: Optional[int] = Field(default=UNSET, alias="PercentProgress")
    """Specifies the percentage of the estimated data that has been transferred."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Specifies whether the cluster snapshot is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """If StorageEncrypted is true, the KMS key identifier for the encrypted cluster snapshot."""

    db_cluster_snapshot_arn: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotArn")
    """The Amazon Resource Name (ARN) for the cluster snapshot."""

    source_db_cluster_snapshot_arn: Optional[str] = Field(default=UNSET, alias="SourceDBClusterSnapshotArn")
    """If the cluster snapshot was copied from a source cluster snapshot, the ARN for the source cluster snapshot;
    otherwise, a null value."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Storage type associated with your cluster snapshot For information on storage types for Amazon DocumentDB
    clusters, see Cluster storage configurations in the Amazon DocumentDB Developer Guide. Valid values for storage type
    - standard | iopt1 Default value is standard"""


class DbClusterSnapshotDict(TypedDict):
    availability_zones: NotRequired[list[str]]
    db_cluster_snapshot_identifier: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    snapshot_create_time: NotRequired[RFC3339DateTime]
    engine: NotRequired[str]
    status: NotRequired[str]
    port: NotRequired[int]
    vpc_id: NotRequired[str]
    cluster_create_time: NotRequired[RFC3339DateTime]
    master_username: NotRequired[str]
    engine_version: NotRequired[str]
    snapshot_type: NotRequired[str]
    percent_progress: NotRequired[int]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    db_cluster_snapshot_arn: NotRequired[str]
    source_db_cluster_snapshot_arn: NotRequired[str]
    storage_type: NotRequired[str]
