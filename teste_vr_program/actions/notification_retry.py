import uuid
import random
import time
import logging
from teste_vr_program.tasks.notification_tasks import validate_notification, process_dlq_notification

LOGGER = logging.getLogger(__name__)

class RetryNotificationProcessor:
    """Responsável por reprocessar notificações que falharam inicialmente"""

    def __init__(self):
        self.notifications_store = {}

    def execute(self, data: dict):
        """Reprocessa a notificação recebida na fila de retry"""

        trace_id = str(uuid.uuid4())
        LOGGER.info("Recebendo notificação para reprocessamento: %s", data)

        self.notifications_store[trace_id] = {
            "traceId": trace_id,
            "mensagemId": str(data["mensagemId"]),
            "conteudoMensagem": data["conteudoMensagem"],
            "tipoNotificacao": data["tipoNotificacao"],
            "status": "REPROCESSAMENTO_INICIADO"
        }

        time.sleep(random.uniform(1, 3))

        if random.random() < 0.2:
            LOGGER.warning(
                "Falha no reprocessamento do traceId %s", trace_id
            )
            self.notifications_store[trace_id]["status"] = "FALHA_FINAL_REPROCESSAMENTO"

            process_dlq_notification.apply_async(
                args=[data],
                task_id=trace_id,
                queue="fila.notificacao.dlq.danilo"
            )
        else:
            LOGGER.info(
                "Reprocessamento bem-sucedido do traceId %s", trace_id
            )
            self.notifications_store[trace_id]["status"] = "REPROCESSADO_COM_SUCESSO"

            validate_notification.apply_async(
                args=[data],
                task_id=trace_id,
                queue="fila.notificacao.validacao.danilo"
            )

        LOGGER.info("Reprocessamento concluído para traceId %s", trace_id)
        return self.notifications_store[trace_id]
