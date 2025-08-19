import uuid
import logging

LOGGER = logging.getLogger(__name__)

class DeadLetterQueueProcessor:
    """Consumidor da Dead Letter Queue (DLQ) para notificações que falharam"""

    def __init__(self):
        self.notifications_store = {}

    def execute(self, data: dict):
        """Recebe a mensagem que foi para a DLQ e registra no log"""

        trace_id = str(uuid.uuid4())
        LOGGER.info("Mensagem enviada para DLQ: %s", data)

        self.notifications_store[trace_id] = {
            "traceId": trace_id,
            "mensagemId": str(data.get("mensagemId")),
            "conteudoMensagem": data.get("conteudoMensagem"),
            "tipoNotificacao": data.get("tipoNotificacao"),
            "status": "DLQ_RECEBIDA"
        }

        LOGGER.warning("Notificação com traceId %s foi para a DLQ e não será processada novamente.",trace_id)

        return self.notifications_store[trace_id]
