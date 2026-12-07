from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyDbInstanceRequest(SdkBaseModel):
    action: Literal["ModifyDBInstance"] = Field(default="ModifyDBInstance", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The instance identifier. This value is stored as a lowercase string. Constraints: Must match the identifier of an
    existing DBInstance."""

    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """The new compute and memory capacity of the instance; for example, db.r5.large. Not all instance classes are
    available in all Amazon Web Services Regions. If you modify the instance class, an outage occurs during the change.
    The change is applied during the next maintenance window, unless ApplyImmediately is specified as true for this
    request. Default: Uses existing setting."""

    apply_immediately: Optional[bool] = Field(default=UNSET, alias="ApplyImmediately")
    """Specifies whether the modifications in this request and any pending modifications are asynchronously applied as
    soon as possible, regardless of the PreferredMaintenanceWindow setting for the instance. If this parameter is set to
    false, changes to the instance are applied during the next maintenance window. Some parameter changes can cause an
    outage and are applied on the next reboot. Default: false"""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """The weekly time range (in UTC) during which system maintenance can occur, which might result in an outage.
    Changing this parameter doesn't result in an outage except in the following situation, and the change is
    asynchronously applied as soon as possible. If there are pending actions that cause a reboot, and the maintenance
    window is changed to include the current time, changing this parameter causes a reboot of the instance. If you are
    moving this window to the current time, there must be at least 30 minutes between the current time and end of the
    window to ensure that pending changes are app"""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """This parameter does not apply to Amazon DocumentDB. Amazon DocumentDB does not perform minor version upgrades
    regardless of the value set."""

    new_db_instance_identifier: Optional[str] = Field(default=UNSET, alias="NewDBInstanceIdentifier")
    """The new instance identifier for the instance when renaming an instance. When you change the instance identifier,
    an instance reboot occurs immediately if you set Apply Immediately to true. It occurs during the next maintenance
    window if you set Apply Immediately to false. This value is stored as a lowercase string. Constraints: Must contain
    from 1 to 63 letters, numbers, or hyphens. The first character must be a letter. Cannot end with a hyphen or contain
    two consecutive hyphens. Example: mydbinstance"""

    ca_certificate_identifier: Optional[str] = Field(default=UNSET, alias="CACertificateIdentifier")
    """Indicates the certificate that needs to be associated with the instance."""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """A value that indicates whether to copy all tags from the DB instance to snapshots of the DB instance. By default,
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

    certificate_rotation_restart: Optional[bool] = Field(default=UNSET, alias="CertificateRotationRestart")
    """Specifies whether the DB instance is restarted when you rotate your SSL/TLS certificate. By default, the DB
    instance is restarted when you rotate your SSL/TLS certificate. The certificate is not updated until the DB instance
    is restarted. Set this parameter only if you are not using SSL/TLS to connect to the DB instance. If you are using
    SSL/TLS to connect to the DB instance, see Updating Your Amazon DocumentDB TLS Certificates and Encrypting Data in
    Transit in the Amazon DocumentDB Developer Guide."""


class ActionModifyDbInstanceRequestDict(TypedDict):
    action: Literal["ModifyDBInstance"]
    version: Literal["2014-10-31"]
    db_instance_identifier: str
    db_instance_class: NotRequired[str]
    apply_immediately: NotRequired[bool]
    preferred_maintenance_window: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    new_db_instance_identifier: NotRequired[str]
    ca_certificate_identifier: NotRequired[str]
    copy_tags_to_snapshot: NotRequired[bool]
    promotion_tier: NotRequired[int]
    enable_performance_insights: NotRequired[bool]
    performance_insights_kms_key_id: NotRequired[str]
    certificate_rotation_restart: NotRequired[bool]
