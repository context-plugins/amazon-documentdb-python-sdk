from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterSnapshotAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterSnapshotAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
