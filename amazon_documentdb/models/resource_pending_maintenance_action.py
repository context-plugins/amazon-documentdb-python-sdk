from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pending_maintenance_action_details import PendingMaintenanceActionDetails, PendingMaintenanceActionDetailsDict


class ResourcePendingMaintenanceAction(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon DocumentDB Amazon Resource Name (ARN) of the resource to which the pending maintenance action
    applies."""

    pending_maintenance_action_details: Optional[list[PendingMaintenanceActionDetails]] = Field(
        default=UNSET, alias="pendingMaintenanceActionDetails"
    )
    """Provides information about a pending maintenance action for a resource."""


class ResourcePendingMaintenanceActionDict(TypedDict):
    resource_arn: NotRequired[str]
    pending_maintenance_action_details: NotRequired[list[PendingMaintenanceActionDetailsDict]]
