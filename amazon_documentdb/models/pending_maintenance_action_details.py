from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PendingMaintenanceActionDetails(SdkBaseModel):
    action: str
    """Displays the specific action of a pending maintenance action."""

    auto_applied_after_date: Optional[str] = Field(default=UNSET, alias="autoAppliedAfterDate")
    """Displays the date of the maintenance window when the action is applied. The maintenance action is applied to the
    resource during its first maintenance window after this date. If this date is specified, any NEXT_MAINTENANCE
    optInType requests are ignored."""

    forced_apply_date: Optional[str] = Field(default=UNSET, alias="forcedApplyDate")
    """Displays the date when the maintenance action is automatically applied. The maintenance action is applied to the
    resource on this date regardless of the maintenance window for the resource. If this date is specified, any
    IMMEDIATE optInType requests are ignored."""

    opt_in_status: Optional[str] = Field(default=UNSET, alias="optInStatus")
    """Displays the type of optInType request that has been received for the resource."""

    current_apply_date: Optional[str] = Field(default=UNSET, alias="currentApplyDate")
    """Displays the effective date when the pending maintenance action is applied to the resource."""

    description: Optional[str] = UNSET
    """Displays a description providing more detail about the maintenance action."""


class PendingMaintenanceActionDetailsDict(TypedDict):
    action: str
    auto_applied_after_date: NotRequired[str]
    forced_apply_date: NotRequired[str]
    opt_in_status: NotRequired[str]
    current_apply_date: NotRequired[str]
    description: NotRequired[str]
