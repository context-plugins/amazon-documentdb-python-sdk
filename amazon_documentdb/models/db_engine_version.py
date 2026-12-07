from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_v2_features_support import ServerlessV2FeaturesSupport, ServerlessV2FeaturesSupportDict
from .upgrade_target import UpgradeTarget, UpgradeTargetDict


class DbEngineVersion(SdkBaseModel):
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the database engine."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the database engine."""

    db_parameter_group_family: Optional[str] = Field(default=UNSET, alias="DBParameterGroupFamily")
    """The name of the parameter group family for the database engine."""

    db_engine_description: Optional[str] = Field(default=UNSET, alias="DBEngineDescription")
    """The description of the database engine."""

    db_engine_version_description: Optional[str] = Field(default=UNSET, alias="DBEngineVersionDescription")
    """The description of the database engine version."""

    valid_upgrade_target: Optional[list[UpgradeTarget]] = Field(default=UNSET, alias="ValidUpgradeTarget")
    """A list of engine versions that this database engine version can be upgraded to."""

    exportable_log_types: Optional[list[str]] = Field(default=UNSET, alias="ExportableLogTypes")
    """The types of logs that the database engine has available for export to Amazon CloudWatch Logs."""

    supports_log_exports_to_cloudwatch_logs: Optional[bool] = Field(
        default=UNSET, alias="SupportsLogExportsToCloudwatchLogs"
    )
    """A value that indicates whether the engine version supports exporting the log types specified by
    ExportableLogTypes to CloudWatch Logs."""

    supported_ca_certificate_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="SupportedCACertificateIdentifiers"
    )
    """A list of the supported CA certificate identifiers. For more information, see Updating Your Amazon DocumentDB TLS
    Certificates and Encrypting Data in Transit in the Amazon DocumentDB Developer Guide."""

    supports_certificate_rotation_without_restart: Optional[bool] = Field(
        default=UNSET, alias="SupportsCertificateRotationWithoutRestart"
    )
    """Indicates whether the engine version supports rotating the server certificate without rebooting the DB
    instance."""

    serverless_v2_features_support: Optional[ServerlessV2FeaturesSupport] = Field(
        default=UNSET, alias="ServerlessV2FeaturesSupport"
    )


class DbEngineVersionDict(TypedDict):
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    db_parameter_group_family: NotRequired[str]
    db_engine_description: NotRequired[str]
    db_engine_version_description: NotRequired[str]
    valid_upgrade_target: NotRequired[list[UpgradeTargetDict]]
    exportable_log_types: NotRequired[list[str]]
    supports_log_exports_to_cloudwatch_logs: NotRequired[bool]
    supported_ca_certificate_identifiers: NotRequired[list[str]]
    supports_certificate_rotation_without_restart: NotRequired[bool]
    serverless_v2_features_support: NotRequired[ServerlessV2FeaturesSupportDict]
