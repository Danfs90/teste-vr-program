import enum
import uuid

from marshmallow import fields, Schema, validate
from marshmallow.validate import OneOf


@enum.unique
class TypeNotification(enum.Enum):
    EMAIL = 'EMAIL'
    SMS = 'SMS'
    PUSH = 'PUSH'

class NotificationSchema(Schema):
    mensagemId = fields.UUID(required=False, load_default=lambda: str(uuid.uuid4()))
    conteudoMensagem = fields.Str(required=True)
    tipoNotificacao = fields.Str(
        required=True,
        validate=validate.OneOf([e.value for e in TypeNotification])
    )