from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PendingMaintenanceAction(SdkBaseModel):
    action: Optional[str] = Field(default=UNSET, alias="Action")
    """The type of pending maintenance action that is available for the resource."""

    auto_applied_after_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AutoAppliedAfterDate")
    """The date of the maintenance window when the action is applied. The maintenance action is applied to the resource
    during its first maintenance window after this date. If this date is specified, any next-maintenance opt-in requests
    are ignored."""

    forced_apply_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ForcedApplyDate")
    """The date when the maintenance action is automatically applied. The maintenance action is applied to the resource
    on this date regardless of the maintenance window for the resource. If this date is specified, any immediate opt-in
    requests are ignored."""

    opt_in_status: Optional[str] = Field(default=UNSET, alias="OptInStatus")
    """Indicates the type of opt-in request that has been received for the resource."""

    current_apply_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CurrentApplyDate")
    """The effective date when the pending maintenance action is applied to the resource."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description providing more detail about the maintenance action."""


class PendingMaintenanceActionDict(TypedDict):
    action: NotRequired[str]
    auto_applied_after_date: NotRequired[RFC3339DateTime]
    forced_apply_date: NotRequired[RFC3339DateTime]
    opt_in_status: NotRequired[str]
    current_apply_date: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
