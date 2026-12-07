from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AddSourceIdentifierToSubscriptionMessage(SdkBaseModel):
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the Amazon DocumentDB event notification subscription that you want to add a source identifier to."""

    source_identifier: str = Field(alias="SourceIdentifier")
    """The identifier of the event source to be added: If the source type is an instance, a DBInstanceIdentifier must be
    provided. If the source type is a security group, a DBSecurityGroupName must be provided. If the source type is a
    parameter group, a DBParameterGroupName must be provided. If the source type is a snapshot, a DBSnapshotIdentifier
    must be provided."""


class AddSourceIdentifierToSubscriptionMessageDict(TypedDict):
    subscription_name: str
    source_identifier: str
