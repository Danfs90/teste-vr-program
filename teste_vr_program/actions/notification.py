import uuid
import random
import time
import logging
from teste_vr_program.tasks.notification_tasks import process_retry_notification

LOGGER = logging.getLogger(__name__)

class NotificationProcessor():
    """Responsável por processar notificações recebidas na fila"""

    def __init__(self):
        self.notifications_store = {}

    def execute(self, data: dict):

        """Processa a notificação recebida"""
        
        LOGGER.info("Iniciando processamento da notificação: %s", data)

        trace_id = str(uuid.uuid4())

        self.notifications_store[trace_id] = {
            "traceId": trace_id,
            "mensagemId": str(data["mensagemId"]),
            "conteudoMensagem": data["conteudoMensagem"],
            "tipoNotificacao": data["tipoNotificacao"],
            "status": "RECEBIDO"
        }

        if random.random() < 0.15:
            LOGGER.warning("Falha aleatória no processamento do traceId %s", trace_id)
            self.notifications_store[trace_id]["status"] = "FALHA_PROCESSAMENTO_INICIAL"

            process_retry_notification.apply_async(
                args=[data],
                task_id=trace_id,
                queue="fila.notificacao.retry.danilo"
            )
            return

        LOGGER.info("Iniciando processamento intermediario do traceId: %s", trace_id)
        
        self.notifications_store[trace_id]["status"] = "ENVIADO_SUCESSO"

        LOGGER.info("Processamento concluído do traceId %s", trace_id)

        return self.notifications_store[trace_id]


