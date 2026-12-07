from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDbInstanceRequest(SdkBaseModel):
    action: Literal["DeleteDBInstance"] = Field(default="DeleteDBInstance", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The instance identifier for the instance to be deleted. This parameter isn't case sensitive. Constraints: Must
    match the name of an existing instance."""


class ActionDeleteDbInstanceRequestDict(TypedDict):
    action: Literal["DeleteDBInstance"]
    version: Literal["2014-10-31"]
    db_instance_identifier: str
