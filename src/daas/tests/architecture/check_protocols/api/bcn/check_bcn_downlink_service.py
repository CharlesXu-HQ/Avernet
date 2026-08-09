from unittest.mock import MagicMock

from daas.community.api.bcn import BcnDownlinkService as BcnDownlinkServiceProtocol
from daas.community.core.repository.api_gateway import APIKeyRepository
from daas.community.core.repository.bot_run import BotRunRepository
from daas.community.core.service.bcn import DefaultBcnDownlinkService
from daas.community.core.service.bcn.uplink import BcnUplinkClient
from daas.community.core.service.bot_run import BotRunner

# Assign value, will trigger mypy type check
_bcn_downlink_service: BcnDownlinkServiceProtocol = DefaultBcnDownlinkService(
    bot_runner=MagicMock(spec=BotRunner),
    api_key_repository=MagicMock(spec=APIKeyRepository),
    bcn_api_key_prefix="test-prefix",
    uplink_client=MagicMock(spec=BcnUplinkClient),
    run_repository=MagicMock(spec=BotRunRepository),
)
