from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterSnapshotAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterSnapshotAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
