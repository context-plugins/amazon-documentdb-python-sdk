from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict


class OrderableDbInstanceOption(SdkBaseModel):
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine type of an instance."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version of an instance."""

    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """The instance class for an instance."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """The license model for an instance."""

    availability_zones: Optional[list[AvailabilityZone]] = Field(default=UNSET, alias="AvailabilityZones")
    """A list of Availability Zones for an instance."""

    vpc: Optional[bool] = Field(default=UNSET, alias="Vpc")
    """Indicates whether an instance is in a virtual private cloud (VPC)."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The storage type to associate with the DB cluster"""


class OrderableDbInstanceOptionDict(TypedDict):
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    db_instance_class: NotRequired[str]
    license_model: NotRequired[str]
    availability_zones: NotRequired[list[AvailabilityZoneDict]]
    vpc: NotRequired[bool]
    storage_type: NotRequired[str]
