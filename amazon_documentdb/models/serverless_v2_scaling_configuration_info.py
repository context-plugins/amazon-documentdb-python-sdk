from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessV2ScalingConfigurationInfo(SdkBaseModel):
    min_capacity: Optional[float] = Field(default=UNSET, alias="MinCapacity")
    """The minimum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless
    cluster. You can specify DCU values in half-step increments, such as 8, 8.5, 9, and so on."""

    max_capacity: Optional[float] = Field(default=UNSET, alias="MaxCapacity")
    """The maximum number of Amazon DocumentDB capacity units (DCUs) for an instance in an Amazon DocumentDB Serverless
    cluster. You can specify DCU values in half-step increments, such as 32, 32.5, 33, and so on."""


class ServerlessV2ScalingConfigurationInfoDict(TypedDict):
    min_capacity: NotRequired[float]
    max_capacity: NotRequired[float]
