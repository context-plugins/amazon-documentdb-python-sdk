from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyGlobalClusterMessage(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier for the global cluster being modified. This parameter isn't case-sensitive. Constraints: Must
    match the identifier of an existing global cluster."""

    new_global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="NewGlobalClusterIdentifier")
    """The new identifier for a global cluster when you modify a global cluster. This value is stored as a lowercase
    string. Must contain from 1 to 63 letters, numbers, or hyphens The first character must be a letter Can't end with a
    hyphen or contain two consecutive hyphens Example: my-cluster2"""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Indicates if the global cluster has deletion protection enabled. The global cluster can't be deleted when
    deletion protection is enabled."""


class ModifyGlobalClusterMessageDict(TypedDict):
    global_cluster_identifier: str
    new_global_cluster_identifier: NotRequired[str]
    deletion_protection: NotRequired[bool]
