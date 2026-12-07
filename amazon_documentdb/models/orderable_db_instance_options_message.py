from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .orderable_db_instance_option import OrderableDbInstanceOption, OrderableDbInstanceOptionDict


class OrderableDbInstanceOptionsMessage(SdkBaseModel):
    orderable_db_instance_options: Optional[list[OrderableDbInstanceOption]] = Field(
        default=UNSET, alias="OrderableDBInstanceOptions"
    )
    """The options that are available for a particular orderable instance."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""


class OrderableDbInstanceOptionsMessageDict(TypedDict):
    orderable_db_instance_options: NotRequired[list[OrderableDbInstanceOptionDict]]
    marker: NotRequired[str]
