from unittest.mock import MagicMock

from daas.community.api.paas import ConnectionManager as ConnectionManagerProtocol
from daas.community.core.repository.local_user_machine import (
    LocalUserMachineRepository,
)
from daas.community.core.service.paas.desktop import ConnectionManager

# Assign value, will trigger mypy type check
_connection_manager: ConnectionManagerProtocol = ConnectionManager(
    repository=MagicMock(spec=LocalUserMachineRepository),
)
