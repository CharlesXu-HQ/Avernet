"""Unified Arca sandbox info model.

Single, community-owned model for ``ArcaSandbox.get_info()`` return values,
derived from the Arca SDK ``SandboxInfo`` surface. All Arca sandbox
implementations (enterprise SDK-backed, community stub, community
local-process) return this model so the SPI has one source of truth for the
sandbox info shape.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from secbaas.community.api.device_manage import (
        OutBoundOperationRule,
        ResourceSpecification,
        Storage,
    )


class ArcaSandboxInfo:
    """Unified Arca sandbox information container.

    Aligns with the Arca SDK ``SyncSandbox.get_info()`` surface:
    ``sandbox_id``, ``status``, ``template_id``, ``resources``,
    ``ttl_in_minutes``, ``ttl_timestamp``, ``envs``, ``snapshot_id``,
    ``metadata``, ``outbound_operation_rule``, ``storage``.

    ``status`` may be an enum-like value exposing ``.value`` or a plain string;
    consumers normalize via
    ``str(status.value) if hasattr(status, "value") else str(status)``.

    Backends may attach extra, backend-specific attributes (e.g. local-process
    only fields) on a returned instance without defining a separate type.
    """

    def __init__(
        self,
        sandbox_id: str,
        status: Any = None,
        template_id: str | None = None,
        resources: ResourceSpecification | None = None,
        ttl_in_minutes: float | int | None = None,
        ttl_timestamp: int | None = None,
        envs: dict[str, Any] | None = None,
        snapshot_id: str | None = None,
        metadata: dict[str, Any] | None = None,
        outbound_operation_rule: OutBoundOperationRule | None = None,
        storage: Storage | None = None,
        **extra: Any,
    ) -> None:
        self.sandbox_id = sandbox_id
        self.status = status
        self.template_id = template_id
        self.resources = resources
        self.ttl_in_minutes = ttl_in_minutes
        self.ttl_timestamp = ttl_timestamp
        self.envs = envs
        self.snapshot_id = snapshot_id
        self.metadata = metadata
        self.outbound_operation_rule = outbound_operation_rule
        self.storage = storage
        for name, value in extra.items():
            setattr(self, name, value)
