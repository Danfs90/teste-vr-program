import logging
import uuid

from flask import Blueprint, jsonify, request

from teste_vr_program.tasks.notification_tasks import send_notification
from teste_vr_program.schema.notification import NotificationSchema

LOGGER = logging.getLogger(__name__)
NOTIFICACOES_STORE = {}

api = Blueprint("notification", __name__, url_prefix="/api")

schema_notification = NotificationSchema()

@api.route('/notificar', methods=['POST'])
def notificar():
    """API para processammento de notificações"""
    data = request.get_json()

    if not data:
        return jsonify({"error": "Payload JSON é obrigatório"}), 400

    try:
        data = schema_notification.load(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    trace_id = str(uuid.uuid4())

    NOTIFICACOES_STORE[trace_id] = {
        "traceId": trace_id,
        "mensagemId": str(data["mensagemId"]),
        "conteudoMensagem": data["conteudoMensagem"],
        "tipoNotificacao": data["tipoNotificacao"],
        "status": "RECEBIDO"
    }

    task_id = send_notification.apply_async(
    args=[data],
    task_id=trace_id,
    queue='fila.notificacao.entrada.danilo'
    )

    LOGGER.info("Notificação recebida: %s, task_id: %s", trace_id, task_id)
    
    return jsonify({
        "traceId": trace_id,
        "mensagemId": data["mensagemId"],
        "conteudoMensagem": data["conteudoMensagem"],
        "tipoNotificacao": data["tipoNotificacao"],
        "status": "RECEBIDO"
    }), 202


@api.route('/notificacao/status/<trace_id>', methods=['GET'])
def consultar_status(trace_id):
    """Consulta o histórico de status de uma notificação pelo traceId"""

    notificacao = NOTIFICACOES_STORE.get(trace_id)

    if not notificacao:
        return jsonify({"error": f"Notificação com traceId {trace_id} não encontrada"}), 404

    return jsonify({
        "traceId": notificacao["traceId"],
        "mensagemId": notificacao["mensagemId"],
        "conteudoMensagem": notificacao["conteudoMensagem"],
        "tipoNotificacao": notificacao["tipoNotificacao"],
        "status": notificacao["status"]
    }), 200