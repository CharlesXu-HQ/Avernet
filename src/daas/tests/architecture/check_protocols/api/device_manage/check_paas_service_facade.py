from unittest.mock import MagicMock

from daas.community.api.device_manage import (
    PaasServiceFacade as PaasServiceFacadeProtocol,
)
from daas.community.api.template_manage import DeviceTemplateManageService
from daas.community.core.repository.device import DeviceRepository
from daas.community.core.service.paas import PaasServiceFacade, PaasServiceFactory

# Assign value, will trigger mypy type check
_paas_service_facade: PaasServiceFacadeProtocol = PaasServiceFacade(
    device_repository=MagicMock(spec=DeviceRepository),
    device_template_service=MagicMock(spec=DeviceTemplateManageService),
    factory=MagicMock(spec=PaasServiceFactory),
)
