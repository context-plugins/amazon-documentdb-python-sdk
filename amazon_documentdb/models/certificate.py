from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Certificate(SdkBaseModel):
    certificate_identifier: Optional[str] = Field(default=UNSET, alias="CertificateIdentifier")
    """The unique key that identifies a certificate. Example: rds-ca-2019"""

    certificate_type: Optional[str] = Field(default=UNSET, alias="CertificateType")
    """The type of the certificate. Example: CA"""

    thumbprint: Optional[str] = Field(default=UNSET, alias="Thumbprint")
    """The thumbprint of the certificate."""

    valid_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFrom")
    """The starting date-time from which the certificate is valid. Example: 2019-07-31T17:57:09Z"""

    valid_till: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidTill")
    """The date-time after which the certificate is no longer valid. Example: 2024-07-31T17:57:09Z"""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) for the certificate. Example: arn:aws:rds:us-east-1::cert:rds-ca-2019"""


class CertificateDict(TypedDict):
    certificate_identifier: NotRequired[str]
    certificate_type: NotRequired[str]
    thumbprint: NotRequired[str]
    valid_from: NotRequired[RFC3339DateTime]
    valid_till: NotRequired[RFC3339DateTime]
    certificate_arn: NotRequired[str]
