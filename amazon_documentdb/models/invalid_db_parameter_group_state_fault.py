from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidDbParameterGroupStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidDbParameterGroupStateFaultDict(TypedDict):
    message: NotRequired[str]
