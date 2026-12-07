from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterSnapshotAttribute(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the manual cluster snapshot attribute. The attribute named restore refers to the list of Amazon Web
    Services accounts that have permission to copy or restore the manual cluster snapshot."""

    attribute_values: Optional[list[str]] = Field(default=UNSET, alias="AttributeValues")
    """The values for the manual cluster snapshot attribute. If the AttributeName field is set to restore, then this
    element returns a list of IDs of the Amazon Web Services accounts that are authorized to copy or restore the manual
    cluster snapshot. If a value of all is in the list, then the manual cluster snapshot is public and available for any
    Amazon Web Services account to copy or restore."""


class DbClusterSnapshotAttributeDict(TypedDict):
    attribute_name: NotRequired[str]
    attribute_values: NotRequired[list[str]]
