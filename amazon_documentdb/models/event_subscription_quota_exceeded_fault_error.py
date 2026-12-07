from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventSubscriptionQuotaExceededFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class EventSubscriptionQuotaExceededFaultErrorDict(TypedDict):
    message: NotRequired[str]
