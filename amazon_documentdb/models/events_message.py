from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class EventsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    events: Optional[list[Event]] = Field(default=UNSET, alias="Events")
    """Detailed information about one or more events."""


class EventsMessageDict(TypedDict):
    marker: NotRequired[str]
    events: NotRequired[list[EventDict]]
