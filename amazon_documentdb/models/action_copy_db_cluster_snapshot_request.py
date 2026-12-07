from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCopyDbClusterSnapshotRequest(SdkBaseModel):
    action: Literal["CopyDBClusterSnapshot"] = Field(default="CopyDBClusterSnapshot", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    source_db_cluster_snapshot_identifier: str = Field(alias="SourceDBClusterSnapshotIdentifier")
    """The identifier of the cluster snapshot to copy. This parameter is not case sensitive. Constraints: Must specify a
    valid cluster snapshot in the available state. If the source cluster snapshot is in the same Amazon Web Services
    Region as the copy, specify a valid snapshot identifier. If the source cluster snapshot is in a different Amazon Web
    Services Region or owned by another Amazon Web Services account, specify the snapshot ARN. Example:
    my-cluster-snapshot1"""

    target_db_cluster_snapshot_identifier: str = Field(alias="TargetDBClusterSnapshotIdentifier")
    """The identifier of the new cluster snapshot to create from the source cluster snapshot. This parameter is not case
    sensitive. Constraints: Must contain from 1 to 63 letters, numbers, or hyphens. The first character must be a
    letter. Cannot end with a hyphen or contain two consecutive hyphens. Example: my-cluster-snapshot2"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The KMS key ID for an encrypted cluster snapshot. The KMS key ID is the Amazon Resource Name (ARN), KMS key
    identifier, or the KMS key alias for the KMS encryption key. If you copy an encrypted cluster snapshot from your
    Amazon Web Services account, you can specify a value for KmsKeyId to encrypt the copy with a new KMS encryption key.
    If you don't specify a value for KmsKeyId, then the copy of the cluster snapshot is encrypted with the same KMS key
    as the source cluster snapshot. If you copy an encrypted cluster snapshot that is shared from another Amazon Web
    Services account, then you must s"""

    pre_signed_url: Optional[str] = Field(default=UNSET, alias="PreSignedUrl")
    """The URL that contains a Signature Version 4 signed request for theCopyDBClusterSnapshot API action in the Amazon
    Web Services Region that contains the source cluster snapshot to copy. You must use the PreSignedUrl parameter when
    copying a cluster snapshot from another Amazon Web Services Region. If you are using an Amazon Web Services SDK tool
    or the CLI, you can specify SourceRegion (or --source-region for the CLI) instead of specifying PreSignedUrl
    manually. Specifying SourceRegion autogenerates a pre-signed URL that is a valid request for the operation that can
    be executed in the source Ama"""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="CopyTags")
    """Set to true to copy all tags from the source cluster snapshot to the target cluster snapshot, and otherwise
    false. The default is false."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the cluster snapshot."""


class ActionCopyDbClusterSnapshotRequestDict(TypedDict):
    action: Literal["CopyDBClusterSnapshot"]
    version: Literal["2014-10-31"]
    source_db_cluster_snapshot_identifier: str
    target_db_cluster_snapshot_identifier: str
    kms_key_id: NotRequired[str]
    pre_signed_url: NotRequired[str]
    copy_tags: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
