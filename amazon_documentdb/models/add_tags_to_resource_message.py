from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsToResourceMessage(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The Amazon DocumentDB resource that the tags are added to. This value is an Amazon Resource Name ."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to be assigned to the Amazon DocumentDB resource."""


class AddTagsToResourceMessageDict(TypedDict):
    resource_name: str
    tags: list[TagModelDict]
