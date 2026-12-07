from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    """An error message describing the validation exception."""

    reason: str
    """The reason why the validation exception occurred (one of unknownOperation, cannotParse, fieldValidationFailed, or
    other)."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """A list of the fields in which the validation exception occurred."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: str
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
