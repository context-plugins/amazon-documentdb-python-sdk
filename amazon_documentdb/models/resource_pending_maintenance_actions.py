from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pending_maintenance_action import PendingMaintenanceAction, PendingMaintenanceActionDict


class ResourcePendingMaintenanceActions(SdkBaseModel):
    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """The Amazon Resource Name (ARN) of the resource that has pending maintenance actions."""

    pending_maintenance_action_details: Optional[list[PendingMaintenanceAction]] = Field(
        default=UNSET, alias="PendingMaintenanceActionDetails"
    )
    """A list that provides details about the pending maintenance actions for the resource."""


class ResourcePendingMaintenanceActionsDict(TypedDict):
    resource_identifier: NotRequired[str]
    pending_maintenance_action_details: NotRequired[list[PendingMaintenanceActionDict]]
