from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidDbInstanceStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidDbInstanceStateFaultErrorDict(TypedDict):
    message: NotRequired[str]
