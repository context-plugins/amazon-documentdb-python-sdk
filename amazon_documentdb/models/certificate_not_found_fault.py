from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class CertificateNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
