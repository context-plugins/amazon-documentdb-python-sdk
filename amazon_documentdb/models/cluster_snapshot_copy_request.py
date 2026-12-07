from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterSnapshotCopyRequest(SdkBaseModel):
    target_snapshot_name: str = Field(alias="targetSnapshotName")
    """The identifier of the new elastic cluster snapshot to create from the source cluster snapshot. This parameter is
    not case sensitive. Constraints: Must contain from 1 to 63 letters, numbers, or hyphens. The first character must be
    a letter. Cannot end with a hyphen or contain two consecutive hyphens. Example: elastic-cluster-snapshot-5"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Web Services KMS key ID for an encrypted elastic cluster snapshot. The Amazon Web Services KMS key ID
    is the Amazon Resource Name (ARN), Amazon Web Services KMS key identifier, or the Amazon Web Services KMS key alias
    for the Amazon Web Services KMS encryption key. If you copy an encrypted elastic cluster snapshot from your Amazon
    Web Services account, you can specify a value for KmsKeyId to encrypt the copy with a new Amazon Web ServicesS KMS
    encryption key. If you don't specify a value for KmsKeyId, then the copy of the elastic cluster snapshot is
    encrypted with the same AWS KMS k"""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="copyTags")
    """Set to true to copy all tags from the source cluster snapshot to the target elastic cluster snapshot. The default
    is false."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to be assigned to the elastic cluster snapshot."""


class ClusterSnapshotCopyRequestDict(TypedDict):
    target_snapshot_name: str
    kms_key_id: NotRequired[str]
    copy_tags: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
