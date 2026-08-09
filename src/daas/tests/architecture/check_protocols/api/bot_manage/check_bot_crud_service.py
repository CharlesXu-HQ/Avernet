from unittest.mock import MagicMock

from daas.community.api.bot_manage import BotCrudService as BotCrudServiceProtocol
from daas.community.api.device_manage import DeviceService
from daas.community.api.template_manage import DeviceTemplateManageService
from daas.community.core.repository.bot import BotRepository
from daas.community.core.repository.bot_device_rel import BotDeviceRelRepository
from daas.community.core.repository.device import DeviceRepository
from daas.community.core.service.bot_manage import DefaultBotCrudService

# Assign value, will trigger mypy type check
_bot_crud_service: BotCrudServiceProtocol = DefaultBotCrudService(
    bot_repo=MagicMock(spec=BotRepository),
    device_repo=MagicMock(spec=DeviceRepository),
    rel_repo=MagicMock(spec=BotDeviceRelRepository),
    device_template_service=MagicMock(spec=DeviceTemplateManageService),
    device_service=MagicMock(spec=DeviceService),
)
