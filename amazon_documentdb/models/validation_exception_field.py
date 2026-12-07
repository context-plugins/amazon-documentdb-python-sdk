from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the field where the validation exception occurred."""

    message: str
    """An error message describing the validation exception in this field."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
