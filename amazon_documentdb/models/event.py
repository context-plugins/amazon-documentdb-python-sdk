from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type_event import SourceTypeEventOrStr


class Event(SdkBaseModel):
    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """Provides the identifier for the source of the event."""

    source_type: Optional[SourceTypeEventOrStr] = Field(default=UNSET, alias="SourceType")
    """Specifies the source type for this event."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Provides the text of this event."""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """Specifies the category for the event."""

    date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Date")
    """Specifies the date and time of the event."""

    source_arn: Optional[str] = Field(default=UNSET, alias="SourceArn")
    """The Amazon Resource Name (ARN) for the event."""


class EventDict(TypedDict):
    source_identifier: NotRequired[str]
    source_type: NotRequired[SourceTypeEventOrStr]
    message: NotRequired[str]
    event_categories: NotRequired[list[str]]
    date: NotRequired[RFC3339DateTime]
    source_arn: NotRequired[str]
