from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterQuotaExceededFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterQuotaExceededFaultDict(TypedDict):
    message: NotRequired[str]
