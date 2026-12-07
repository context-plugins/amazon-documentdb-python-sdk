from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessDeniedExceptionError(SdkBaseModel):
    message: str
    """An error message explaining why access was denied."""


class AccessDeniedExceptionErrorDict(TypedDict):
    message: str
