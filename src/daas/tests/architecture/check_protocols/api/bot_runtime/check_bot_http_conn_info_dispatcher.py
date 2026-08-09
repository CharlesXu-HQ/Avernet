from unittest.mock import MagicMock

from daas.community.api.bot_runtime import (
    BotHttpConnInfoDispatcher as BotHttpConnInfoDispatcherProtocol,
)
from daas.community.api.device_manage import PaasServiceFacade
from daas.community.core.repository.bot import BotRepository
from daas.community.core.repository.device import DeviceRepository
from daas.community.core.service.bot_runtime.dispatcher import (
    DefaultBotHttpConnInfoDispatcher,
)

# Assign value, will trigger mypy type check
_bot_http_conn_info_dispatcher: BotHttpConnInfoDispatcherProtocol = (
    DefaultBotHttpConnInfoDispatcher(
        bot_repo=MagicMock(spec=BotRepository),
        device_repo=MagicMock(spec=DeviceRepository),
        paas_facade=MagicMock(spec=PaasServiceFacade),
    )
)
