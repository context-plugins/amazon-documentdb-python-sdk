from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CertificateDetails(SdkBaseModel):
    ca_identifier: Optional[str] = Field(default=UNSET, alias="CAIdentifier")
    """The CA identifier of the CA certificate used for the DB instance's server certificate."""

    valid_till: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidTill")
    """The expiration date of the DB instance’s server certificate."""


class CertificateDetailsDict(TypedDict):
    ca_identifier: NotRequired[str]
    valid_till: NotRequired[RFC3339DateTime]
