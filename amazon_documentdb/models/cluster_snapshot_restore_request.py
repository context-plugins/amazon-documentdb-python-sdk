from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterSnapshotRestoreRequest(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """The name of the elastic cluster."""

    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="vpcSecurityGroupIds")
    """A list of EC2 VPC security groups to associate with the elastic cluster."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The Amazon EC2 subnet IDs for the elastic cluster."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The KMS key identifier to use to encrypt the new Amazon DocumentDB elastic clusters cluster. The KMS key
    identifier is the Amazon Resource Name (ARN) for the KMS encryption key. If you are creating a cluster using the
    same Amazon account that owns this KMS encryption key, you can use the KMS key alias instead of the ARN as the KMS
    encryption key. If an encryption key is not specified here, Amazon DocumentDB uses the default encryption key that
    KMS creates for your account. Your account has a different default encryption key for each Amazon Region."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of the tag names to be assigned to the restored elastic cluster, in the form of an array of key-value
    pairs in which the key is the tag name and the value is the key value."""

    shard_capacity: Optional[int] = Field(default=UNSET, alias="shardCapacity")
    """The capacity of each shard in the new restored elastic cluster."""

    shard_instance_count: Optional[int] = Field(default=UNSET, alias="shardInstanceCount")
    """The number of replica instances applying to all shards in the elastic cluster. A shardInstanceCount value of 1
    means there is one writer instance, and any additional instances are replicas that can be used for reads and to
    improve availability."""


class ClusterSnapshotRestoreRequestDict(TypedDict):
    cluster_name: str
    vpc_security_group_ids: NotRequired[list[str]]
    subnet_ids: NotRequired[list[str]]
    kms_key_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    shard_capacity: NotRequired[int]
    shard_instance_count: NotRequired[int]
