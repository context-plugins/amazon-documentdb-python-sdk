from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpgradeTarget(SdkBaseModel):
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the upgrade target database engine."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the upgrade target database engine."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The version of the database engine that an instance can be upgraded to."""

    auto_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoUpgrade")
    """A value that indicates whether the target version is applied to any source DB instances that have
    AutoMinorVersionUpgrade set to true."""

    is_major_version_upgrade: Optional[bool] = Field(default=UNSET, alias="IsMajorVersionUpgrade")
    """A value that indicates whether a database engine is upgraded to a major version."""


class UpgradeTargetDict(TypedDict):
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    description: NotRequired[str]
    auto_upgrade: NotRequired[bool]
    is_major_version_upgrade: NotRequired[bool]
