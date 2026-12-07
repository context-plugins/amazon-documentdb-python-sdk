from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterQuotaExceededFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterQuotaExceededFaultErrorDict(TypedDict):
    message: NotRequired[str]
