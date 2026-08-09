from dependency_injector import containers, providers

from daas.community.core.database import db_manager as _db_manager
from daas.community.core.repository.ac_bot import OrmAcBotRepository
from daas.community.core.repository.ac_bot_publish import OrmAcBotPublishRepository
from daas.community.core.repository.api_gateway import OrmAPIKeyRepository
from daas.community.core.repository.bot import OrmBotRepository
from daas.community.core.repository.bot_device_rel import OrmBotDeviceRelRepository
from daas.community.core.repository.bot_qpm import OrmBotQpmRepository
from daas.community.core.repository.bot_run import OrmBotRunRepository
from daas.community.core.repository.bot_run_queue import OrmBotRunQueueRepository
from daas.community.core.repository.bot_run_queue_chunk import (
    OrmBotRunQueueChunkRepository,
)
from daas.community.core.repository.bot_session import OrmBotSessionRepository
from daas.community.core.repository.device import OrmDeviceRepository
from daas.community.core.repository.device_binding import OrmDeviceBindingRepository
from daas.community.core.repository.device_template import (
    OrmDeviceTemplateRepository,
)
from daas.community.core.repository.distributed_lock import (
    OrmDistributedLockRepository,
)
from daas.community.core.repository.file_transfer_ticket import OrmTicketRepository
from daas.community.core.repository.local_user_machine import (
    OrmLocalUserMachineRepository,
)
from daas.community.core.repository.publish import OrmPublishRepository
from daas.community.core.repository.publish_batch import OrmPublishBatchRepository
from daas.community.core.repository.publish_record import OrmPublishRecordRepository
from daas.community.core.repository.resource_key import OrmResourceKeyRepository
from daas.community.core.repository.session_file_ticket import (
    OrmSessionTicketRepository,
)
from daas.community.core.repository.system_config import OrmSystemConfigRepository
from daas.community.core.repository.tenant import OrmTenantRepository
from daas.community.core.repository.ws_relay_session import (
    OrmWsRelaySessionRepository,
)
from daas.community.logger import get_logger

logger = get_logger("bootstrap")

# Shared db_manager provider — avoids repeating providers.Object() 17 times.
_db_provider = providers.Object(_db_manager)


def _orm_repo(repo_cls, **extra_kwargs):
    """Build a ``Singleton(repo_cls, database=_db_provider, **extra_kwargs)`` provider."""
    return providers.Singleton(repo_cls, database=_db_provider, **extra_kwargs)


class CoreRepositoryContainer(containers.DeclarativeContainer):
    config = providers.Configuration()
    db_manager = _db_provider

    ac_bot_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmAcBotRepository),
        SQLITE_ORM=_orm_repo(OrmAcBotRepository),
    )
    ac_bot_publish_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmAcBotPublishRepository),
        SQLITE_ORM=_orm_repo(OrmAcBotPublishRepository),
    )
    api_gateway_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmAPIKeyRepository),
        SQLITE_ORM=_orm_repo(OrmAPIKeyRepository),
    )
    bot_device_rel_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotDeviceRelRepository),
        SQLITE_ORM=_orm_repo(OrmBotDeviceRelRepository),
    )
    bot_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotRepository, rel_repo=bot_device_rel_repository),
        SQLITE_ORM=_orm_repo(OrmBotRepository, rel_repo=bot_device_rel_repository),
    )
    bot_run_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotRunRepository),
        SQLITE_ORM=_orm_repo(OrmBotRunRepository),
    )
    bot_qpm_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotQpmRepository),
        SQLITE_ORM=_orm_repo(OrmBotQpmRepository),
    )
    bot_run_queue_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotRunQueueRepository),
        SQLITE_ORM=_orm_repo(OrmBotRunQueueRepository),
    )
    bot_run_queue_chunk_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotRunQueueChunkRepository),
        SQLITE_ORM=_orm_repo(OrmBotRunQueueChunkRepository),
    )
    bot_session_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmBotSessionRepository),
        SQLITE_ORM=_orm_repo(OrmBotSessionRepository),
    )
    device_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmDeviceRepository),
        SQLITE_ORM=_orm_repo(OrmDeviceRepository),
    )
    device_binding_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmDeviceBindingRepository),
        SQLITE_ORM=_orm_repo(OrmDeviceBindingRepository),
    )
    device_template_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmDeviceTemplateRepository),
        SQLITE_ORM=_orm_repo(OrmDeviceTemplateRepository),
    )
    distributed_lock_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmDistributedLockRepository),
        SQLITE_ORM=_orm_repo(OrmDistributedLockRepository),
    )
    local_user_machine_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmLocalUserMachineRepository),
        SQLITE_ORM=_orm_repo(OrmLocalUserMachineRepository),
    )
    publish_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmPublishRepository),
        SQLITE_ORM=_orm_repo(OrmPublishRepository),
    )
    publish_batch_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmPublishBatchRepository),
        SQLITE_ORM=_orm_repo(OrmPublishBatchRepository),
    )
    publish_record_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmPublishRecordRepository),
        SQLITE_ORM=_orm_repo(OrmPublishRecordRepository),
    )
    resource_key_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmResourceKeyRepository),
        SQLITE_ORM=_orm_repo(OrmResourceKeyRepository),
    )
    system_config_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmSystemConfigRepository),
        SQLITE_ORM=_orm_repo(OrmSystemConfigRepository),
    )
    tenant_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmTenantRepository),
        SQLITE_ORM=_orm_repo(OrmTenantRepository),
    )
    ws_relay_session_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmWsRelaySessionRepository),
        SQLITE_ORM=_orm_repo(OrmWsRelaySessionRepository),
    )
    ticket_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmTicketRepository),
        SQLITE_ORM=_orm_repo(OrmTicketRepository),
    )

    session_ticket_repository = providers.Selector(
        config.plugins.database.plugin_database,
        ZDAS_ORM=_orm_repo(OrmSessionTicketRepository),
        SQLITE_ORM=_orm_repo(OrmSessionTicketRepository),
    )
