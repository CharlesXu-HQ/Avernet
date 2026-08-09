from unittest.mock import MagicMock

from daas.community.api.auth import AuthService as AuthServiceProtocol
from daas.community.core.service.auth_service import AuthService
from daas.community.spi.auth import AuthPlugin

# Assign value, will trigger mypy type check
_auth_service: AuthServiceProtocol = AuthService(
    plugin=MagicMock(spec=AuthPlugin),
)
