from unittest.mock import MagicMock

from daas.community.api.api_gateway import APIKeyService as APIKeyServiceProtocol
from daas.community.core.repository.api_gateway import APIKeyRepository
from daas.community.core.service.api_gateway import DefaultAPIKeyService

# Assign value, will trigger mypy type check
_api_key_service: APIKeyServiceProtocol = DefaultAPIKeyService(
    repository=MagicMock(spec=APIKeyRepository),
)
