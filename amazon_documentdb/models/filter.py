from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Filter(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the filter. Filter names are case sensitive."""

    values: list[str] = Field(alias="Values")
    """One or more filter values. Filter values are case sensitive."""


class FilterDict(TypedDict):
    name: str
    values: list[str]
