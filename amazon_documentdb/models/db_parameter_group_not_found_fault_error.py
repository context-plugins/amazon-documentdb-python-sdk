from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbParameterGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
