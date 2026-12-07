from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbInstanceMessage(SdkBaseModel):
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The instance identifier for the instance to be deleted. This parameter isn't case sensitive. Constraints: Must
    match the name of an existing instance."""


class DeleteDbInstanceMessageDict(TypedDict):
    db_instance_identifier: str
