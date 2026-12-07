from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
