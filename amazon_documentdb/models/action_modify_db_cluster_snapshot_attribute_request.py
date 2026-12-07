from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyDbClusterSnapshotAttributeRequest(SdkBaseModel):
    action: Literal["ModifyDBClusterSnapshotAttribute"] = Field(
        default="ModifyDBClusterSnapshotAttribute", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier for the cluster snapshot to modify the attributes for."""

    attribute_name: str = Field(alias="AttributeName")
    """The name of the cluster snapshot attribute to modify. To manage authorization for other Amazon Web Services
    accounts to copy or restore a manual cluster snapshot, set this value to restore."""

    values_to_add: Optional[list[str]] = Field(default=UNSET, alias="ValuesToAdd")
    """A list of cluster snapshot attributes to add to the attribute specified by AttributeName. To authorize other
    Amazon Web Services accounts to copy or restore a manual cluster snapshot, set this list to include one or more
    Amazon Web Services account IDs. To make the manual cluster snapshot restorable by any Amazon Web Services account,
    set it to all. Do not add the all value for any manual cluster snapshots that contain private information that you
    don't want to be available to all Amazon Web Services accounts."""

    values_to_remove: Optional[list[str]] = Field(default=UNSET, alias="ValuesToRemove")
    """A list of cluster snapshot attributes to remove from the attribute specified by AttributeName. To remove
    authorization for other Amazon Web Services accounts to copy or restore a manual cluster snapshot, set this list to
    include one or more Amazon Web Services account identifiers. To remove authorization for any Amazon Web Services
    account to copy or restore the cluster snapshot, set it to all . If you specify all, an Amazon Web Services account
    whose account ID is explicitly added to the restore attribute can still copy or restore a manual cluster
    snapshot."""


class ActionModifyDbClusterSnapshotAttributeRequestDict(TypedDict):
    action: Literal["ModifyDBClusterSnapshotAttribute"]
    version: Literal["2014-10-31"]
    db_cluster_snapshot_identifier: str
    attribute_name: str
    values_to_add: NotRequired[list[str]]
    values_to_remove: NotRequired[list[str]]
