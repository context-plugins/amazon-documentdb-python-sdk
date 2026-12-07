from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
