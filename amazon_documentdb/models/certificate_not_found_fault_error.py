from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class CertificateNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
