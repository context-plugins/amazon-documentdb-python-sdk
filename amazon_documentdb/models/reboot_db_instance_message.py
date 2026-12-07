from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RebootDbInstanceMessage(SdkBaseModel):
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The instance identifier. This parameter is stored as a lowercase string. Constraints: Must match the identifier
    of an existing DBInstance."""

    force_failover: Optional[bool] = Field(default=UNSET, alias="ForceFailover")
    """When true, the reboot is conducted through a Multi-AZ failover. Constraint: You can't specify true if the
    instance is not configured for Multi-AZ."""


class RebootDbInstanceMessageDict(TypedDict):
    db_instance_identifier: str
    force_failover: NotRequired[bool]
