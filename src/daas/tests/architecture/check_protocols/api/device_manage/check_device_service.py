from unittest.mock import AsyncMock, MagicMock

from daas.community.api.device_manage import (
    DeviceService as DeviceServiceProtocol,
)
from daas.community.api.device_manage import (
    PaasServiceFacade,
)
from daas.community.api.template_manage import DeviceTemplateManageService
from daas.community.core.repository.device import DeviceRepository
from daas.community.core.service.device_manage import DefaultDeviceService
from daas.community.spi.secret import SecretStorePlugin

# Assign value, will trigger mypy type check
_device_service: DeviceServiceProtocol = DefaultDeviceService(
    paas_facade=MagicMock(spec=PaasServiceFacade),
    repository=MagicMock(spec=DeviceRepository),
    device_template_service=MagicMock(spec=DeviceTemplateManageService),
    secret_plugin=MagicMock(spec=SecretStorePlugin),
    callback_handler=MagicMock(
        handle=AsyncMock(return_value={"status": "ok"}),
    ),
)
