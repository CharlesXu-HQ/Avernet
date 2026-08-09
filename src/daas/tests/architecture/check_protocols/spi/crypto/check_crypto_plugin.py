from unittest.mock import MagicMock

from daas.community.plugins.crypto.real import RealCryptoPlugin
from daas.community.spi.crypto import CryptoPlugin as CryptoPluginProtocol

# Assign value, will trigger mypy type check
_crypto_plugin: CryptoPluginProtocol = RealCryptoPlugin(
    secret_store=MagicMock(),
    env="dev",
)
