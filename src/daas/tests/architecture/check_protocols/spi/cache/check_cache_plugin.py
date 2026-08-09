from daas.community.plugins.cache.real import RealCachePlugin

from daas.community.spi.cache import CachePlugin as CachePluginProtocol

# Assign value, will trigger mypy type check
_cache_plugin: CachePluginProtocol = RealCachePlugin()
