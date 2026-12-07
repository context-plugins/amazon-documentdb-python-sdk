from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalClusterAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalClusterAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
