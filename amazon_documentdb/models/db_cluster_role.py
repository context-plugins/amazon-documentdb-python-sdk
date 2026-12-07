from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterRole(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAMrole that is associated with the DB cluster."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Describes the state of association between the IAMrole and the cluster. The Status property returns one of the
    following values: ACTIVE - The IAMrole ARN is associated with the cluster and can be used to access other Amazon Web
    Services services on your behalf. PENDING - The IAMrole ARN is being associated with the cluster. INVALID - The
    IAMrole ARN is associated with the cluster, but the cluster cannot assume the IAMrole to access other Amazon Web
    Services services on your behalf."""


class DbClusterRoleDict(TypedDict):
    role_arn: NotRequired[str]
    status: NotRequired[str]
