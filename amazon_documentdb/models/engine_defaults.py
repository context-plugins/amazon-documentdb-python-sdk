from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class EngineDefaults(SdkBaseModel):
    db_parameter_group_family: Optional[str] = Field(default=UNSET, alias="DBParameterGroupFamily")
    """The name of the cluster parameter group family to return the engine parameter information for."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """The parameters of a particular cluster parameter group family."""


class EngineDefaultsDict(TypedDict):
    db_parameter_group_family: NotRequired[str]
    marker: NotRequired[str]
    parameters: NotRequired[list[ParameterDict]]
