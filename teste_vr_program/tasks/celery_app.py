import logging
from celery import Celery
from kombu import Queue
from teste_vr_program import config

LOGGER = logging.getLogger(__name__)

celery = Celery(
    "teste_vr_program",
    broker=config.BROKER_URL,
    backend=None,
    include=["teste_vr_program.tasks.notification_tasks"],
)

celery.conf.task_default_queue = "default"

celery.conf.task_queues = (
    Queue("default", routing_key="default"),
    Queue("notificar", routing_key="notificar"),
    Queue("fila.notificacao.entrada.danilo", routing_key="fila.notificacao.entrada.danilo"),
    Queue("fila.notificacao.retry.danilo", routing_key="fila.notificacao.retry.danilo"),
    Queue("fila.notificacao.validacao.danilo", routing_key="fila.notificacao.validacao.danilo"),
    Queue("fila.notificacao.dlq.danilo", routing_key="fila.notificacao.dlq.danilo")
)

celery.conf.task_routes = {
    "fila.notificacao.entrada.danilo": {
        "queue": "fila.notificacao.entrada.danilo",
        "routing_key": "fila.notificacao.entrada.danilo",
    },
    "fila.notificacao.retry.danilo": {
        "queue": "fila.notificacao.retry.danilo",
        "routing_key": "fila.notificacao.retry.danilo",
    },
    "fila.notificacao.validacao.danilo": {
        "queue": "fila.notificacao.validacao.danilo",
        "routing_key": "fila.notificacao.validacao.danilo",
    },
    "fila.notificacao.dlq.danilo": {
        "queue": "fila.notificacao.dlq.danilo",
        "routing_key": "fila.notificacao.dlq.danilo",
    },
}

LOGGER.info("Celery worker inicializado, pronto para processar filas.")
