from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterSnapshotNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterSnapshotNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
