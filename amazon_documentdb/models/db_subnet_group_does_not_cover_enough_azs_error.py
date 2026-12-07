from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSubnetGroupDoesNotCoverEnoughAZsError(SdkBaseModel):
    message: Optional[str] = UNSET


class DbSubnetGroupDoesNotCoverEnoughAZsErrorDict(TypedDict):
    message: NotRequired[str]
