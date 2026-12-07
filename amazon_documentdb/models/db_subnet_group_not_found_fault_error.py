from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSubnetGroupNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbSubnetGroupNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
