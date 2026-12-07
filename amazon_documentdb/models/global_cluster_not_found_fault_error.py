from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalClusterNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalClusterNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
