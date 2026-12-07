from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidDbParameterGroupStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidDbParameterGroupStateFaultErrorDict(TypedDict):
    message: NotRequired[str]
