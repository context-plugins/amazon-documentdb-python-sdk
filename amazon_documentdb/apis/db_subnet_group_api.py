from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.create_db_subnet_group_error import CreateDbSubnetGroupErrorBody, create_db_subnet_group_error_mapper
from ..errors.delete_db_subnet_group_error import DeleteDbSubnetGroupErrorBody, delete_db_subnet_group_error_mapper
from ..errors.describe_db_subnet_groups_error import (
    DescribeDbSubnetGroupsErrorBody,
    describe_db_subnet_groups_error_mapper,
)
from ..errors.modify_db_subnet_group_error import ModifyDbSubnetGroupErrorBody, modify_db_subnet_group_error_mapper
from ..models.action_create_db_subnet_group_request import (
    ActionCreateDbSubnetGroupRequest,
    ActionCreateDbSubnetGroupRequestDict,
)
from ..models.action_delete_db_subnet_group_request import (
    ActionDeleteDbSubnetGroupRequest,
    ActionDeleteDbSubnetGroupRequestDict,
)
from ..models.action_describe_db_subnet_groups_request import (
    ActionDescribeDbSubnetGroupsRequest,
    ActionDescribeDbSubnetGroupsRequestDict,
)
from ..models.action_modify_db_subnet_group_request import (
    ActionModifyDbSubnetGroupRequest,
    ActionModifyDbSubnetGroupRequestDict,
)
from ..server.server import Server


class DbSubnetGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbSubnetGroupApiWithRawResponse(client, server, auth)

    def create_db_subnet_group(
        self,
        body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new subnet group. subnet groups must contain at least one subnet in at least two Availability Zones
        in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupAlreadyExistsFault; DBSubnetGroupDoesNotCoverEnoughAZs;
                DBSubnetGroupQuotaExceededFault; DBSubnetQuotaExceededFault; InvalidSubnet ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_db_subnet_group(body, request_options=request_options))

    def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupNotFoundFault InvalidDBSubnetGroupStateFault; InvalidDBSubnetStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_subnet_group(body, request_options=request_options))

    def describe_db_subnet_groups(
        self,
        body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only
        the descriptions of the specified DBSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_subnet_groups(body, request_options=request_options))

    def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing subnet group. subnet groups must contain at least one subnet in at least two
        Availability Zones in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupDoesNotCoverEnoughAZs; DBSubnetQuotaExceededFault; InvalidSubnet; SubnetAlreadyInUse
                DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_subnet_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbSubnetGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncDbSubnetGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbSubnetGroupApiWithRawResponse(client, server, auth)

    async def create_db_subnet_group(
        self,
        body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new subnet group. subnet groups must contain at least one subnet in at least two Availability Zones
        in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupAlreadyExistsFault; DBSubnetGroupDoesNotCoverEnoughAZs;
                DBSubnetGroupQuotaExceededFault; DBSubnetQuotaExceededFault; InvalidSubnet ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_subnet_group(body, request_options=request_options))

    async def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupNotFoundFault InvalidDBSubnetGroupStateFault; InvalidDBSubnetStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_subnet_group(body, request_options=request_options))

    async def describe_db_subnet_groups(
        self,
        body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only
        the descriptions of the specified DBSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_subnet_groups(body, request_options=request_options))

    async def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing subnet group. subnet groups must contain at least one subnet in at least two
        Availability Zones in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupDoesNotCoverEnoughAZs; DBSubnetQuotaExceededFault; InvalidSubnet; SubnetAlreadyInUse
                DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_subnet_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDbSubnetGroupApiWithRawResponse:
        return self._with_raw_response


class DbSubnetGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_subnet_group(
        self,
        body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbSubnetGroupErrorBody]:
        """Creates a new subnet group. subnet groups must contain at least one subnet in at least two Availability Zones
        in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbSubnetGroupErrorBody]:
        """Deletes a subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    def describe_db_subnet_groups(
        self,
        body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbSubnetGroupsErrorBody]:
        """Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only
        the descriptions of the specified DBSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBSubnetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_subnet_groups_error_mapper,
            request_options=request_options,
        )

    def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbSubnetGroupErrorBody]:
        """Modifies an existing subnet group. subnet groups must contain at least one subnet in at least two
        Availability Zones in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_subnet_group_error_mapper,
            request_options=request_options,
        )


class AsyncDbSubnetGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_subnet_group(
        self,
        body: ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbSubnetGroupErrorBody]:
        """Creates a new subnet group. subnet groups must contain at least one subnet in at least two Availability Zones
        in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbSubnetGroupRequest | ActionCreateDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbSubnetGroupErrorBody]:
        """Deletes a subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def describe_db_subnet_groups(
        self,
        body: ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbSubnetGroupsErrorBody]:
        """Returns a list of DBSubnetGroup descriptions. If a DBSubnetGroupName is specified, the list will contain only
        the descriptions of the specified DBSubnetGroup.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBSubnetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbSubnetGroupsRequest | ActionDescribeDbSubnetGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_subnet_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbSubnetGroupErrorBody]:
        """Modifies an existing subnet group. subnet groups must contain at least one subnet in at least two
        Availability Zones in the Amazon Web Services Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_subnet_group_error_mapper,
            request_options=request_options,
        )
