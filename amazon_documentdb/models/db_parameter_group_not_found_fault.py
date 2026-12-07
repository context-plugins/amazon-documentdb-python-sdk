from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroupNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbParameterGroupNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
