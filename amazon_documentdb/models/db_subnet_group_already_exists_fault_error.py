from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSubnetGroupAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbSubnetGroupAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
