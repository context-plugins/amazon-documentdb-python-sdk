from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalClusterNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalClusterNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
