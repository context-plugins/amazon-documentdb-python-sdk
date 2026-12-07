from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveSourceIdentifierFromSubscriptionMessage(SdkBaseModel):
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the Amazon DocumentDB event notification subscription that you want to remove a source identifier
    from."""

    source_identifier: str = Field(alias="SourceIdentifier")
    """The source identifier to be removed from the subscription, such as the instance identifier for an instance, or
    the name of a security group."""


class RemoveSourceIdentifierFromSubscriptionMessageDict(TypedDict):
    subscription_name: str
    source_identifier: str
