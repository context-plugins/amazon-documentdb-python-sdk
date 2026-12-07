from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterMasterUserSecret(SdkBaseModel):
    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """The Amazon Resource Name (ARN) of the secret."""

    secret_status: Optional[str] = Field(default=UNSET, alias="SecretStatus")
    """The status of the secret. The possible status values include the following: creating - The secret is being
    created. active - The secret is available for normal use and rotation. rotating - The secret is being rotated.
    impaired - The secret can be used to access database credentials, but it can't be rotated. A secret might have this
    status if, for example, permissions are changed so that Amazon DocumentDB can no longer access either the secret or
    the KMS key for the secret. When a secret has this status, you can correct the condition that caused the status.
    Alternatively, modify the instance to"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The Amazon Web Services KMS key identifier that is used to encrypt the secret."""


class ClusterMasterUserSecretDict(TypedDict):
    secret_arn: NotRequired[str]
    secret_status: NotRequired[str]
    kms_key_id: NotRequired[str]
