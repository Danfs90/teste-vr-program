import uuid
import random
import time
import logging
from teste_vr_program.tasks.notification_tasks import process_dlq_notification

LOGGER = logging.getLogger(__name__)

class FinalNotificationProcessor:
    """Responsável pelo processamento final de validação/envio de notificações"""

    def __init__(self):
        self.notifications_store = {}

    def execute(self, data: dict):
        """Processa a notificação recebida na fila de validação final"""

        trace_id = str(uuid.uuid4())
        LOGGER.info("Recebendo notificação para envio final: %s", data)

        self.notifications_store[trace_id] = {
            "traceId": trace_id,
            "mensagemId": str(data["mensagemId"]),
            "conteudoMensagem": data["conteudoMensagem"],
            "tipoNotificacao": data["tipoNotificacao"],
            "status": "VALIDACAO_INICIADA"
        }

        time.sleep(random.uniform(0.5, 1))

        if random.random() < 0.05:
            LOGGER.warning("Falha no envio final do traceId %s", trace_id)
            self.notifications_store[trace_id]["status"] = "FALHA_ENVIO_FINAL"

            process_dlq_notification.apply_async(
                args=[data],
                task_id=trace_id,
                queue="fila.notificacao.dlq.danilo"
            )
        else:
            LOGGER.info("Envio final bem-sucedido do traceId %s", trace_id)
            self.notifications_store[trace_id]["status"] = "ENVIADO_SUCESSO"

        LOGGER.info("Processamento final concluído para traceId %s", trace_id)
        return self.notifications_store[trace_id]
