from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_v2_platform_version_info import ServerlessV2PlatformVersionInfo, ServerlessV2PlatformVersionInfoDict


class ServerlessV2PlatformVersionsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    serverless_v2_platform_versions: Optional[list[ServerlessV2PlatformVersionInfo]] = Field(
        default=UNSET, alias="ServerlessV2PlatformVersions"
    )
    """A list of ServerlessV2PlatformVersionInfo elements."""


class ServerlessV2PlatformVersionsMessageDict(TypedDict):
    marker: NotRequired[str]
    serverless_v2_platform_versions: NotRequired[list[ServerlessV2PlatformVersionInfoDict]]
