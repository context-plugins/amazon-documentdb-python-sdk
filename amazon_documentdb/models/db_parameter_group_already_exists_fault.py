from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroupAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbParameterGroupAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
