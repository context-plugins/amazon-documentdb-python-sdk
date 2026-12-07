from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSnapshotAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbSnapshotAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
