from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Shard(SdkBaseModel):
    shard_id: str = Field(alias="shardId")
    """The ID of the shard."""

    create_time: str = Field(alias="createTime")
    """The time when the shard was created in Universal Coordinated Time (UTC)."""

    status: str
    """The current status of the shard."""


class ShardDict(TypedDict):
    shard_id: str
    create_time: str
    status: str
