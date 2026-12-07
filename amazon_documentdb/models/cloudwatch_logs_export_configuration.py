from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchLogsExportConfiguration(SdkBaseModel):
    enable_log_types: Optional[list[str]] = Field(default=UNSET, alias="EnableLogTypes")
    """The list of log types to enable."""

    disable_log_types: Optional[list[str]] = Field(default=UNSET, alias="DisableLogTypes")
    """The list of log types to disable."""


class CloudwatchLogsExportConfigurationDict(TypedDict):
    enable_log_types: NotRequired[list[str]]
    disable_log_types: NotRequired[list[str]]
