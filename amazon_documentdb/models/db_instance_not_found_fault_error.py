from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbInstanceNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbInstanceNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
