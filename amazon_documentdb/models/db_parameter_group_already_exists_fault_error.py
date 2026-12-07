from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroupAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbParameterGroupAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
