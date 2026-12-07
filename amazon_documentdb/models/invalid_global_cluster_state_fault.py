from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidGlobalClusterStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidGlobalClusterStateFaultDict(TypedDict):
    message: NotRequired[str]
