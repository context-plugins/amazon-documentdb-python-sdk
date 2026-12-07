from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalClusterAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalClusterAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
