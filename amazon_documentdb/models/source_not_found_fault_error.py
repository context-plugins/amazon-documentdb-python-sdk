from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class SourceNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
