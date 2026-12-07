from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_pending_maintenance_action import ResourcePendingMaintenanceAction, ResourcePendingMaintenanceActionDict


class ListPendingMaintenanceActionsOutput(SdkBaseModel):
    resource_pending_maintenance_actions: list[ResourcePendingMaintenanceAction] = Field(
        alias="resourcePendingMaintenanceActions"
    )
    """Provides information about a pending maintenance action for a resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An optional pagination token provided by a previous request. If this parameter is displayed, the responses will
    include only records beyond the marker, up to the value specified by maxResults."""


class ListPendingMaintenanceActionsOutputDict(TypedDict):
    resource_pending_maintenance_actions: list[ResourcePendingMaintenanceActionDict]
    next_token: NotRequired[str]
