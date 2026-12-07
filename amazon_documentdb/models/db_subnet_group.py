from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet import Subnet, SubnetDict


class DbSubnetGroup(SdkBaseModel):
    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """The name of the subnet group."""

    db_subnet_group_description: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupDescription")
    """Provides the description of the subnet group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Provides the virtual private cloud (VPC) ID of the subnet group."""

    subnet_group_status: Optional[str] = Field(default=UNSET, alias="SubnetGroupStatus")
    """Provides the status of the subnet group."""

    subnets: Optional[list[Subnet]] = Field(default=UNSET, alias="Subnets")
    """Detailed information about one or more subnets within a subnet group."""

    db_subnet_group_arn: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupArn")
    """The Amazon Resource Name (ARN) for the DB subnet group."""

    supported_network_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedNetworkTypes")
    """The network type of the DB subnet group. Valid Values: IPV4 | DUAL A DBSubnetGroup can support only the IPv4
    protocol or the IPv4 and the IPv6 protocols (DUAL)."""


class DbSubnetGroupDict(TypedDict):
    db_subnet_group_name: NotRequired[str]
    db_subnet_group_description: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_group_status: NotRequired[str]
    subnets: NotRequired[list[SubnetDict]]
    db_subnet_group_arn: NotRequired[str]
    supported_network_types: NotRequired[list[str]]
