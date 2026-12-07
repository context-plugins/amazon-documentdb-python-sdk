from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterSnapshotNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class DbClusterSnapshotNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
