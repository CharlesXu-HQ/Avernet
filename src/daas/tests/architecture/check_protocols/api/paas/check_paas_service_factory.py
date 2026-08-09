from unittest.mock import AsyncMock, MagicMock

from daas.community.api.paas import PaasServiceFactory as PaasServiceFactoryProtocol
from daas.community.api.template_manage import DeviceTemplateManageService
from daas.community.core.repository.device import DeviceRepository
from daas.community.core.repository.device_template import DeviceTemplateRepository
from daas.community.core.repository.local_user_machine import (
    LocalUserMachineRepository,
)
from daas.community.core.repository.publish_record import PublishRecordRepository
from daas.community.core.service.paas import PaasServiceFactory
from daas.community.core.service.paas.desktop import ConnectionManager
from daas.community.spi.sandbox import PaasSandboxPlugins
from daas.community.spi.secret import SecretStorePlugin

# Assign value, will trigger mypy type check
_paas_service_factory: PaasServiceFactoryProtocol = PaasServiceFactory(
    template_service=MagicMock(spec=DeviceTemplateManageService),
    connection_manager=MagicMock(spec=ConnectionManager),
    worker_router=MagicMock(),
    instance_router=MagicMock(),
    device_template_repository=MagicMock(spec=DeviceTemplateRepository),
    device_repository=MagicMock(spec=DeviceRepository),
    publish_record_repository=MagicMock(spec=PublishRecordRepository),
    local_user_machine_repository=MagicMock(spec=LocalUserMachineRepository),
    paas_sandbox_plugins=MagicMock(spec=PaasSandboxPlugins),
    secret_plugin=MagicMock(spec=SecretStorePlugin),
    callback_handler=MagicMock(
        handle=AsyncMock(return_value={"status": "ok"}),
    ),
)
