from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class CertificateMessage(SdkBaseModel):
    certificates: Optional[list[Certificate]] = Field(default=UNSET, alias="Certificates")
    """A list of certificates for this Amazon Web Services account."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided if the number of records retrieved is greater than MaxRecords. If this
    parameter is specified, the marker specifies the next record in the list. Including the value of Marker in the next
    call to DescribeCertificates results in the next page of certificates."""


class CertificateMessageDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]
    marker: NotRequired[str]
