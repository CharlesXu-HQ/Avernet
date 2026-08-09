from unittest.mock import MagicMock

from daas.community.api.device_manage import ArcaCredentials
from daas.community.api.paas import PaasService as PaasServiceProtocol
from daas.community.core.service.paas import ArcaPaasService
from daas.community.spi.sandbox.arca import ArcaSandboxPlugin

# Assign value, will trigger mypy type check
_paas_service: PaasServiceProtocol = ArcaPaasService(
    credentials=MagicMock(spec=ArcaCredentials),
    arca_sandbox_plugin=MagicMock(spec=ArcaSandboxPlugin),
)
