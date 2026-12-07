from __future__ import annotations

from typing import Any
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
    async_json_decoder,
    empty_response,
    form_body,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_tags_to_resource_error import AddTagsToResourceErrorBody, add_tags_to_resource_error_mapper
from ..errors.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error import (
    ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody,
    list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.remove_tags_from_resource_error import (
    RemoveTagsFromResourceErrorBody,
    remove_tags_from_resource_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.action_add_tags_to_resource_request import (
    ActionAddTagsToResourceRequest,
    ActionAddTagsToResourceRequestDict,
)
from ..models.action_list_tags_for_resource_request import (
    ActionListTagsForResourceRequest,
    ActionListTagsForResourceRequestDict,
)
from ..models.action_remove_tags_from_resource_request import (
    ActionRemoveTagsFromResourceRequest,
    ActionRemoveTagsFromResourceRequestDict,
)
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..server.server import Server


class TagApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagApiWithRawResponse(client, server, auth)

    def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds metadata tags to an Amazon DocumentDB resource. You can use these tags with cost allocation reporting to
        track costs that are associated with Amazon DocumentDB resources or in a Condition statement in an Identity and
        Access Management (IAM) policy for Amazon DocumentDB.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.add_tags_to_resource(body, request_options=request_options))

    def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags on an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(body, request_options=request_options))

    def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists all tags on a elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
                resource_arn, request_options=request_options
            ),
        )

    def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes metadata tags from an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags_from_resource(body, request_options=request_options))

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds metadata tags to an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes metadata tags from an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            tag_keys: The tag keys to be removed from the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> TagApiWithRawResponse:
        return self._with_raw_response


class AsyncTagApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagApiWithRawResponse(client, server, auth)

    async def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds metadata tags to an Amazon DocumentDB resource. You can use these tags with cost allocation reporting to
        track costs that are associated with Amazon DocumentDB resources or in a Condition statement in an Identity and
        Access Management (IAM) policy for Amazon DocumentDB.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags_to_resource(body, request_options=request_options))

    async def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags on an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_resource(body, request_options=request_options))

    async def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists all tags on a elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
                resource_arn, request_options=request_options
            ),
        )

    async def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes metadata tags from an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags_from_resource(body, request_options=request_options))

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds metadata tags to an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes metadata tags from an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            tag_keys: The tag keys to be removed from the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagApiWithRawResponse:
        return self._with_raw_response


class TagApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds metadata tags to an Amazon DocumentDB resource. You can use these tags with cost allocation reporting to
        track costs that are associated with Amazon DocumentDB resources or in a Condition statement in an Identity and
        Access Management (IAM) policy for Amazon DocumentDB.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTagsToResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags on an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ListTagsForResourceResponse, ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody
    ]:
        """Lists all tags on a elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/tags/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes metadata tags from an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTagsFromResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds metadata tags to an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/tags/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes metadata tags from an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            tag_keys: The tag keys to be removed from the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/tags/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds metadata tags to an Amazon DocumentDB resource. You can use these tags with cost allocation reporting to
        track costs that are associated with Amazon DocumentDB resources or in a Condition statement in an Identity and
        Access Management (IAM) policy for Amazon DocumentDB.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTagsToResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags on an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ListTagsForResourceResponse, ListTagsForResourceAmazonDocumentDbWithMongoDbCompatibilityTagApiErrorBody
    ]:
        """Lists all tags on a elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/tags/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_document_db_with_mongo_db_compatibility_tag_api_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes metadata tags from an Amazon DocumentDB resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTagsFromResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds metadata tags to an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/tags/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes metadata tags from an elastic cluster resource

        Args:
            resource_arn: The ARN identifier of the elastic cluster resource.
            tag_keys: The tag keys to be removed from the elastic cluster resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_document_db_with_mongo_db_compatibility_cluster_api(
                "/tags/{resourceArn}"
            ),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
