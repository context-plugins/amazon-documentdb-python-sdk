from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
