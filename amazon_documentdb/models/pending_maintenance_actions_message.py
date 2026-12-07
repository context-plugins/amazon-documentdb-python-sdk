from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_pending_maintenance_actions import (
    ResourcePendingMaintenanceActions,
    ResourcePendingMaintenanceActionsDict,
)


class PendingMaintenanceActionsMessage(SdkBaseModel):
    pending_maintenance_actions: Optional[list[ResourcePendingMaintenanceActions]] = Field(
        default=UNSET, alias="PendingMaintenanceActions"
    )
    """The maintenance actions to be applied."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class PendingMaintenanceActionsMessageDict(TypedDict):
    pending_maintenance_actions: NotRequired[list[ResourcePendingMaintenanceActionsDict]]
    marker: NotRequired[str]
