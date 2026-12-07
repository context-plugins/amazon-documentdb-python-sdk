from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_pending_maintenance_action import ResourcePendingMaintenanceAction, ResourcePendingMaintenanceActionDict


class ApplyPendingMaintenanceActionOutput(SdkBaseModel):
    resource_pending_maintenance_action: ResourcePendingMaintenanceAction = Field(
        alias="resourcePendingMaintenanceAction"
    )


class ApplyPendingMaintenanceActionOutputDict(TypedDict):
    resource_pending_maintenance_action: ResourcePendingMaintenanceActionDict
