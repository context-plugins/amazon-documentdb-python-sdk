from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    """An error message describing the failure."""

    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that could not be located."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that could not be found."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
