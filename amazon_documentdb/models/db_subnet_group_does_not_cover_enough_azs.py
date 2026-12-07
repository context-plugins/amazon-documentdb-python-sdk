from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSubnetGroupDoesNotCoverEnoughAZs(SdkBaseModel):
    message: Optional[str] = UNSET


class DbSubnetGroupDoesNotCoverEnoughAZsDict(TypedDict):
    message: NotRequired[str]
