from unittest.mock import MagicMock

from daas.community.api.template_manage import (
    DeviceTemplateManageService as DeviceTemplateManageServiceProtocol,
)
from daas.community.api.tenant_manage import TenantManageService
from daas.community.core.repository.device_template import DeviceTemplateRepository
from daas.community.core.service.template_manage import DefaultDeviceTemplateService
from daas.community.spi.secret import SecretStorePlugin

# Assign value, will trigger mypy type check
_device_template_manage_service: DeviceTemplateManageServiceProtocol = (
    DefaultDeviceTemplateService(
        repository=MagicMock(spec=DeviceTemplateRepository),
        tenant_service=MagicMock(spec=TenantManageService),
        secret_plugin=MagicMock(spec=SecretStorePlugin),
    )
)
