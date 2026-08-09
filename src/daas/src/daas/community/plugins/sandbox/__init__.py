"""Device plugins — stub and real implementations."""

from daas.community.plugins.sandbox.arca import (
    StubArcaSandboxPlugin,
)
from daas.community.plugins.sandbox.desktop import (
    RealDesktopSandboxPlugin,
    StubDesktopSandboxPlugin,
)

__all__ = [
    "RealDesktopSandboxPlugin",
    "StubArcaSandboxPlugin",
    "StubDesktopSandboxPlugin",
]
