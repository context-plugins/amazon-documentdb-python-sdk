from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionApplyPendingMaintenanceActionRequest(SdkBaseModel):
    action: Literal["ApplyPendingMaintenanceAction"] = Field(default="ApplyPendingMaintenanceAction", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    resource_identifier: str = Field(alias="ResourceIdentifier")
    """The Amazon Resource Name (ARN) of the resource that the pending maintenance action applies to."""

    apply_action: str = Field(alias="ApplyAction")
    """The pending maintenance action to apply to this resource. Valid values: system-update, db-upgrade"""

    opt_in_type: str = Field(alias="OptInType")
    """A value that specifies the type of opt-in request or undoes an opt-in request. An opt-in request of type
    immediate can't be undone. Valid values: immediate - Apply the maintenance action immediately. next-maintenance -
    Apply the maintenance action during the next maintenance window for the resource. undo-opt-in - Cancel any existing
    next-maintenance opt-in requests."""


class ActionApplyPendingMaintenanceActionRequestDict(TypedDict):
    action: Literal["ApplyPendingMaintenanceAction"]
    version: Literal["2014-10-31"]
    resource_identifier: str
    apply_action: str
    opt_in_type: str
