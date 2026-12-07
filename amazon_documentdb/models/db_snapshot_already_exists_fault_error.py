from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSnapshotAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbSnapshotAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
