from unittest.mock import MagicMock

from daas.community.api.bot_manage import (
    BotCrudService,
)
from daas.community.api.bot_manage import (
    BotManageService as BotManageServiceProtocol,
)
from daas.community.api.health_check.bot import BotHealthCheckerService
from daas.community.api.publish_manage import PublishService
from daas.community.core.repository.bot import BotRepository
from daas.community.core.repository.device import DeviceRepository
from daas.community.core.repository.system_config import SystemConfigRepository
from daas.community.core.service.bot_manage import DefaultBotManagementService

# Assign value, will trigger mypy type check
_bot_manage_service: BotManageServiceProtocol = DefaultBotManagementService(
    bot_repo=MagicMock(spec=BotRepository),
    device_repo=MagicMock(spec=DeviceRepository),
    system_config_repo=MagicMock(spec=SystemConfigRepository),
    publish_service=MagicMock(spec=PublishService),
    bot_service=MagicMock(spec=BotCrudService),
    health_checker=MagicMock(spec=BotHealthCheckerService),
)
