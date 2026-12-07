from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ResourceNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
