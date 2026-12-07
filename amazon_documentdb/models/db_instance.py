from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .certificate_details import CertificateDetails, CertificateDetailsDict
from .db_instance_status_info import DbInstanceStatusInfo, DbInstanceStatusInfoDict
from .db_subnet_group import DbSubnetGroup, DbSubnetGroupDict
from .endpoint import Endpoint, EndpointDict
from .pending_modified_values import PendingModifiedValues, PendingModifiedValuesDict
from .vpc_security_group_membership import VpcSecurityGroupMembership, VpcSecurityGroupMembershipDict


class DbInstance(SdkBaseModel):
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    """Contains a user-provided database identifier. This identifier is the unique key that identifies an instance."""

    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """Contains the name of the compute and memory capacity class of the instance."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Provides the name of the database engine to be used for this instance."""

    db_instance_status: Optional[str] = Field(default=UNSET, alias="DBInstanceStatus")
    """Specifies the current state of this database."""

    endpoint: Optional[Endpoint] = Field(default=UNSET, alias="Endpoint")
    instance_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InstanceCreateTime")
    """Provides the date and time that the instance was created."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="PreferredBackupWindow")
    """Specifies the daily time range during which automated backups are created if automated backups are enabled, as
    determined by the BackupRetentionPeriod."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """Specifies the number of days for which automatic snapshots are retained."""

    vpc_security_groups: Optional[list[VpcSecurityGroupMembership]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """Provides a list of VPC security group elements that the instance belongs to."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """Specifies the name of the Availability Zone that the instance is located in."""

    db_subnet_group: Optional[DbSubnetGroup] = Field(default=UNSET, alias="DBSubnetGroup")
    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time
    (UTC)."""

    pending_modified_values: Optional[PendingModifiedValues] = Field(default=UNSET, alias="PendingModifiedValues")
    latest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestRestorableTime")
    """Specifies the latest time to which a database can be restored with point-in-time restore."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Indicates the database engine version."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """Does not apply. This parameter does not apply to Amazon DocumentDB. Amazon DocumentDB does not perform minor
    version upgrades regardless of the value set."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    """Not supported. Amazon DocumentDB does not currently support public endpoints. The value of PubliclyAccessible is
    always false."""

    status_infos: Optional[list[DbInstanceStatusInfo]] = Field(default=UNSET, alias="StatusInfos")
    """The status of a read replica. If the instance is not a read replica, this is blank."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """Contains the name of the cluster that the instance is a member of if the instance is a member of a cluster."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Specifies whether or not the instance is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """If StorageEncrypted is true, the KMS key identifier for the encrypted instance."""

    dbi_resource_id: Optional[str] = Field(default=UNSET, alias="DbiResourceId")
    """The Amazon Web Services Region-unique, immutable identifier for the instance. This identifier is found in
    CloudTrail log entries whenever the KMS key for the instance is accessed."""

    ca_certificate_identifier: Optional[str] = Field(default=UNSET, alias="CACertificateIdentifier")
    """The identifier of the CA certificate for this DB instance."""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """A value that indicates whether to copy tags from the DB instance to snapshots of the DB instance. By default,
    tags are not copied."""

    promotion_tier: Optional[int] = Field(default=UNSET, alias="PromotionTier")
    """A value that specifies the order in which an Amazon DocumentDB replica is promoted to the primary instance after
    a failure of the existing primary instance."""

    db_instance_arn: Optional[str] = Field(default=UNSET, alias="DBInstanceArn")
    """The Amazon Resource Name (ARN) for the instance."""

    enabled_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnabledCloudwatchLogsExports")
    """A list of log types that this instance is configured to export to CloudWatch Logs."""

    certificate_details: Optional[CertificateDetails] = Field(default=UNSET, alias="CertificateDetails")
    performance_insights_enabled: Optional[bool] = Field(default=UNSET, alias="PerformanceInsightsEnabled")
    """Set to true if Amazon RDS Performance Insights is enabled for the DB instance, and otherwise false."""

    performance_insights_kms_key_id: Optional[str] = Field(default=UNSET, alias="PerformanceInsightsKMSKeyId")
    """The KMS key identifier for encryption of Performance Insights data. The KMS key ID is the Amazon Resource Name
    (ARN), KMS key identifier, or the KMS key alias for the KMS encryption key."""


class DbInstanceDict(TypedDict):
    db_instance_identifier: NotRequired[str]
    db_instance_class: NotRequired[str]
    engine: NotRequired[str]
    db_instance_status: NotRequired[str]
    endpoint: NotRequired[EndpointDict]
    instance_create_time: NotRequired[RFC3339DateTime]
    preferred_backup_window: NotRequired[str]
    backup_retention_period: NotRequired[int]
    vpc_security_groups: NotRequired[list[VpcSecurityGroupMembershipDict]]
    availability_zone: NotRequired[str]
    db_subnet_group: NotRequired[DbSubnetGroupDict]
    preferred_maintenance_window: NotRequired[str]
    pending_modified_values: NotRequired[PendingModifiedValuesDict]
    latest_restorable_time: NotRequired[RFC3339DateTime]
    engine_version: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    publicly_accessible: NotRequired[bool]
    status_infos: NotRequired[list[DbInstanceStatusInfoDict]]
    db_cluster_identifier: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    dbi_resource_id: NotRequired[str]
    ca_certificate_identifier: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
    promotion_tier: NotRequired[int]
    db_instance_arn: NotRequired[str]
    enabled_cloudwatch_logs_exports: NotRequired[list[str]]
    certificate_details: NotRequired[CertificateDetailsDict]
    performance_insights_enabled: NotRequired[bool]
    performance_insights_kms_key_id: NotRequired[str]
