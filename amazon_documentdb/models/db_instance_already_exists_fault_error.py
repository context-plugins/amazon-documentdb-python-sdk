from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbInstanceAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbInstanceAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
