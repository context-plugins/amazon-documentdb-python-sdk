from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateDbInstanceRequest(SdkBaseModel):
    action: Literal["CreateDBInstance"] = Field(default="CreateDBInstance", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The instance identifier. This parameter is stored as a lowercase string. Constraints: Must contain from 1 to 63
    letters, numbers, or hyphens. The first character must be a letter. Cannot end with a hyphen or contain two
    consecutive hyphens. Example: mydbinstance"""

    db_instance_class: str = Field(alias="DBInstanceClass")
    """The compute and memory capacity of the instance; for example, db.r5.large."""

    engine: str = Field(alias="Engine")
    """The name of the database engine to be used for this instance. Valid value: docdb"""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Amazon EC2 Availability Zone that the instance is created in. Default: A random, system-chosen Availability
    Zone in the endpoint's Amazon Web Services Region. Example: us-east-1d"""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The time range each week during which system maintenance can occur, in Universal Coordinated Time (UTC). Format:
    ddd:hh24:mi-ddd:hh24:mi The default is a 30-minute window selected at random from an 8-hour block of time for each
    Amazon Web Services Region, occurring on a random day of the week. Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun
    Constraints: Minimum 30-minute window."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """This parameter does not apply to Amazon DocumentDB. Amazon DocumentDB does not perform minor version upgrades
    regardless of the value set. Default: false"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the instance. You can assign up to 10 tags to an instance."""

    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The identifier of the cluster that the instance will belong to."""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """A value that indicates whether to copy tags from the DB instance to snapshots of the DB instance. By default,
    tags are not copied."""

    promotion_tier: Optional[int] = Field(default=UNSET, alias="PromotionTier")
    """A value that specifies the order in which an Amazon DocumentDB replica is promoted to the primary instance after
    a failure of the existing primary instance. Default: 1 Valid values: 0-15"""

    enable_performance_insights: Optional[bool] = Field(default=UNSET, alias="EnablePerformanceInsights")
    """A value that indicates whether to enable Performance Insights for the DB Instance. For more information, see
    Using Amazon Performance Insights."""

    performance_insights_kms_key_id: Optional[str] = Field(default=UNSET, alias="PerformanceInsightsKMSKeyId")
    """The KMS key identifier for encryption of Performance Insights data. The KMS key identifier is the key ARN, key
    ID, alias ARN, or alias name for the KMS key. If you do not specify a value for PerformanceInsightsKMSKeyId, then
    Amazon DocumentDB uses your default KMS key. There is a default KMS key for your Amazon Web Services account. Your
    Amazon Web Services account has a different default KMS key for each Amazon Web Services region."""

    ca_certificate_identifier: Optional[str] = Field(default=UNSET, alias="CACertificateIdentifier")
    """The CA certificate identifier to use for the DB instance's server certificate. For more information, see Updating
    Your Amazon DocumentDB TLS Certificates and Encrypting Data in Transit in the Amazon DocumentDB Developer Guide."""


class ActionCreateDbInstanceRequestDict(TypedDict):
    action: Literal["CreateDBInstance"]
    version: Literal["2014-10-31"]
    db_instance_identifier: str
    db_instance_class: str
    engine: str
    availability_zone: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    db_cluster_identifier: str
    copy_tags_to_snapshot: NotRequired[bool]
    promotion_tier: NotRequired[int]
    enable_performance_insights: NotRequired[bool]
    performance_insights_kms_key_id: NotRequired[str]
    ca_certificate_identifier: NotRequired[str]
