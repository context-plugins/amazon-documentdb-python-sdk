from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventSubscription(SdkBaseModel):
    customer_aws_id: Optional[str] = Field(default=UNSET, alias="CustomerAwsId")
    """The Amazon Web Services customer account that is associated with the Amazon DocumentDB event notification
    subscription."""

    cust_subscription_id: Optional[str] = Field(default=UNSET, alias="CustSubscriptionId")
    """The Amazon DocumentDB event notification subscription ID."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="SnsTopicArn")
    """The topic ARN of the Amazon DocumentDB event notification subscription."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the Amazon DocumentDB event notification subscription. Constraints: Can be one of the following:
    creating, modifying, deleting, active, no-permission, topic-not-exist The no-permission status indicates that Amazon
    DocumentDB no longer has permission to post to the SNS topic. The topic-not-exist status indicates that the topic
    was deleted after the subscription was created."""

    subscription_creation_time: Optional[str] = Field(default=UNSET, alias="SubscriptionCreationTime")
    """The time at which the Amazon DocumentDB event notification subscription was created."""

    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The source type for the Amazon DocumentDB event notification subscription."""

    source_ids_list: Optional[list[str]] = Field(default=UNSET, alias="SourceIdsList")
    """A list of source IDs for the Amazon DocumentDB event notification subscription."""

    event_categories_list: Optional[list[str]] = Field(default=UNSET, alias="EventCategoriesList")
    """A list of event categories for the Amazon DocumentDB event notification subscription."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """A Boolean value indicating whether the subscription is enabled. A value of true indicates that the subscription
    is enabled."""

    event_subscription_arn: Optional[str] = Field(default=UNSET, alias="EventSubscriptionArn")
    """The Amazon Resource Name (ARN) for the event subscription."""


class EventSubscriptionDict(TypedDict):
    customer_aws_id: NotRequired[str]
    cust_subscription_id: NotRequired[str]
    sns_topic_arn: NotRequired[str]
    status: NotRequired[str]
    subscription_creation_time: NotRequired[str]
    source_type: NotRequired[str]
    source_ids_list: NotRequired[list[str]]
    event_categories_list: NotRequired[list[str]]
    enabled: NotRequired[bool]
    event_subscription_arn: NotRequired[str]
