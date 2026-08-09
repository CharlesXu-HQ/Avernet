from unittest.mock import MagicMock

from daas.community.api.config_manage import (
    SystemConfigManageService as SystemConfigManageServiceProtocol,
)
from daas.community.core.repository.system_config import SystemConfigRepository
from daas.community.core.service.config_manage import (
    DefaultSystemConfigManageService,
)

# Assign value, will trigger mypy type check
_system_config_manage_service: SystemConfigManageServiceProtocol = (
    DefaultSystemConfigManageService(
        repository=MagicMock(spec=SystemConfigRepository),
    )
)
