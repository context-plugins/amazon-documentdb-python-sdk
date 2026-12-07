from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAddSourceIdentifierToSubscriptionRequest(SdkBaseModel):
    action: Literal["AddSourceIdentifierToSubscription"] = Field(
        default="AddSourceIdentifierToSubscription", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the Amazon DocumentDB event notification subscription that you want to add a source identifier to."""

    source_identifier: str = Field(alias="SourceIdentifier")
    """The identifier of the event source to be added: If the source type is an instance, a DBInstanceIdentifier must be
    provided. If the source type is a security group, a DBSecurityGroupName must be provided. If the source type is a
    parameter group, a DBParameterGroupName must be provided. If the source type is a snapshot, a DBSnapshotIdentifier
    must be provided."""


class ActionAddSourceIdentifierToSubscriptionRequestDict(TypedDict):
    action: Literal["AddSourceIdentifierToSubscription"]
    version: Literal["2014-10-31"]
    subscription_name: str
    source_identifier: str
