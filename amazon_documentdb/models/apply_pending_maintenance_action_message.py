from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApplyPendingMaintenanceActionMessage(SdkBaseModel):
    resource_identifier: str = Field(alias="ResourceIdentifier")
    """The Amazon Resource Name (ARN) of the resource that the pending maintenance action applies to."""

    apply_action: str = Field(alias="ApplyAction")
    """The pending maintenance action to apply to this resource. Valid values: system-update, db-upgrade"""

    opt_in_type: str = Field(alias="OptInType")
    """A value that specifies the type of opt-in request or undoes an opt-in request. An opt-in request of type
    immediate can't be undone. Valid values: immediate - Apply the maintenance action immediately. next-maintenance -
    Apply the maintenance action during the next maintenance window for the resource. undo-opt-in - Cancel any existing
    next-maintenance opt-in requests."""


class ApplyPendingMaintenanceActionMessageDict(TypedDict):
    resource_identifier: str
    apply_action: str
    opt_in_type: str
