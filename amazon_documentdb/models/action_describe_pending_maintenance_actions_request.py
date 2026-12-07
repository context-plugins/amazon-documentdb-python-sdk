from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribePendingMaintenanceActionsRequest(SdkBaseModel):
    action: Literal["DescribePendingMaintenanceActions"] = Field(
        default="DescribePendingMaintenanceActions", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    resource_identifier: Optional[str] = Field(default=UNSET, alias="ResourceIdentifier")
    """The ARN of a resource to return pending maintenance actions for."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """A filter that specifies one or more resources to return pending maintenance actions for. Supported filters:
    db-cluster-id - Accepts cluster identifiers and cluster Amazon Resource Names (ARNs). The results list includes only
    pending maintenance actions for the clusters identified by these ARNs. db-instance-id - Accepts instance identifiers
    and instance ARNs. The results list includes only pending maintenance actions for the DB instances identified by
    these ARNs."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token (marker) is included in the response so that the remaining results can be retrieved.
    Default: 100 Constraints: Minimum 20, maximum 100."""


class ActionDescribePendingMaintenanceActionsRequestDict(TypedDict):
    action: Literal["DescribePendingMaintenanceActions"]
    version: Literal["2014-10-31"]
    resource_identifier: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    marker: NotRequired[str]
    max_records: NotRequired[int]
