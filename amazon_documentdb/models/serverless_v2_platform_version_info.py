from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_v2_features_support import ServerlessV2FeaturesSupport, ServerlessV2FeaturesSupportDict


class ServerlessV2PlatformVersionInfo(SdkBaseModel):
    serverless_v2_platform_version: Optional[str] = Field(default=UNSET, alias="ServerlessV2PlatformVersion")
    """The version number of the serverless platform."""

    serverless_v2_platform_version_description: Optional[str] = Field(
        default=UNSET, alias="ServerlessV2PlatformVersionDescription"
    )
    """The description of the serverless platform."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the database engine."""

    serverless_v2_features_support: Optional[ServerlessV2FeaturesSupport] = Field(
        default=UNSET, alias="ServerlessV2FeaturesSupport"
    )
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the serverless platform. Valid statuses are the following: enabled - The platform version is in
    use. disabled - The platform version is not in use."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Specifies whether this platform version is the default version for the engine. The default platform version is
    the version used for new DB clusters."""


class ServerlessV2PlatformVersionInfoDict(TypedDict):
    serverless_v2_platform_version: NotRequired[str]
    serverless_v2_platform_version_description: NotRequired[str]
    engine: NotRequired[str]
    serverless_v2_features_support: NotRequired[ServerlessV2FeaturesSupportDict]
    status: NotRequired[str]
    is_default: NotRequired[bool]
