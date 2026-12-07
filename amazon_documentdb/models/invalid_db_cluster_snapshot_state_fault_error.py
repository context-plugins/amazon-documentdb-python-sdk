from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidDbClusterSnapshotStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidDbClusterSnapshotStateFaultErrorDict(TypedDict):
    message: NotRequired[str]
