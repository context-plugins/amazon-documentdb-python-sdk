from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_pending_maintenance_actions import (
    ResourcePendingMaintenanceActions,
    ResourcePendingMaintenanceActionsDict,
)


class ApplyPendingMaintenanceActionResult(SdkBaseModel):
    resource_pending_maintenance_actions: Optional[ResourcePendingMaintenanceActions] = Field(
        default=UNSET, alias="ResourcePendingMaintenanceActions"
    )


class ApplyPendingMaintenanceActionResultDict(TypedDict):
    resource_pending_maintenance_actions: NotRequired[ResourcePendingMaintenanceActionsDict]
