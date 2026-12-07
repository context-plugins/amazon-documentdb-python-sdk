from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PendingActionRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon DocumentDB Amazon Resource Name (ARN) of the resource to which the pending maintenance action
    applies."""

    apply_action: str = Field(alias="applyAction")
    """The pending maintenance action to apply to the resource. Valid actions are: ENGINE_UPDATE ENGINE_UPGRADE
    SECURITY_UPDATE OS_UPDATE MASTER_USER_PASSWORD_UPDATE"""

    opt_in_type: str = Field(alias="optInType")
    """A value that specifies the type of opt-in request, or undoes an opt-in request. An opt-in request of type
    IMMEDIATE can't be undone."""

    apply_on: Optional[str] = Field(default=UNSET, alias="applyOn")
    """A specific date to apply the pending maintenance action. Required if opt-in-type is APPLY_ON. Format: yyyy/MM/dd
    HH:mm-yyyy/MM/dd HH:mm"""


class PendingActionRequestDict(TypedDict):
    resource_arn: str
    apply_action: str
    opt_in_type: str
    apply_on: NotRequired[str]
