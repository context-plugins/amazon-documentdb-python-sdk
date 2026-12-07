from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterSnapshot(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="subnetIds")
    """The Amazon EC2 subnet IDs for the elastic cluster."""

    snapshot_name: str = Field(alias="snapshotName")
    """The name of the elastic cluster snapshot."""

    snapshot_arn: str = Field(alias="snapshotArn")
    """The ARN identifier of the elastic cluster snapshot."""

    snapshot_creation_time: str = Field(alias="snapshotCreationTime")
    """The time when the elastic cluster snapshot was created in Universal Coordinated Time (UTC)."""

    cluster_arn: str = Field(alias="clusterArn")
    """The ARN identifier of the elastic cluster."""

    cluster_creation_time: str = Field(alias="clusterCreationTime")
    """The time when the elastic cluster was created in Universal Coordinated Time (UTC)."""

    status: str
    """The status of the elastic cluster snapshot."""

    vpc_security_group_ids: list[str] = Field(alias="vpcSecurityGroupIds")
    """A list of EC2 VPC security groups to associate with the elastic cluster."""

    admin_user_name: str = Field(alias="adminUserName")
    """The name of the elastic cluster administrator."""

    kms_key_id: str = Field(alias="kmsKeyId")
    """The KMS key identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a
    cluster using the same Amazon account that owns this KMS encryption key, you can use the KMS key alias instead of
    the ARN as the KMS encryption key. If an encryption key is not specified here, Amazon DocumentDB uses the default
    encryption key that KMS creates for your account. Your account has a different default encryption key for each
    Amazon Region."""

    snapshot_type: Optional[str] = Field(default=UNSET, alias="snapshotType")
    """The type of cluster snapshots to be returned. You can specify one of the following values: automated - Return all
    cluster snapshots that Amazon DocumentDB has automatically created for your Amazon Web Services account. manual -
    Return all cluster snapshots that you have manually created for your Amazon Web Services account."""


class ClusterSnapshotDict(TypedDict):
    subnet_ids: list[str]
    snapshot_name: str
    snapshot_arn: str
    snapshot_creation_time: str
    cluster_arn: str
    cluster_creation_time: str
    status: str
    vpc_security_group_ids: list[str]
    admin_user_name: str
    kms_key_id: str
    snapshot_type: NotRequired[str]
