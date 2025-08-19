import logging

from flask import Flask
from flask_cors import CORS
from flask_log_request_id import current_request_id, RequestID

from teste_vr_program import config
from teste_vr_program.apis import notification
from teste_vr_program.util import config_base_logger

config_base_logger()

LOGGER = logging.getLogger(__name__)
LOGGER.info('Iniciando %s %s', config.APP_NAME, config.APP_VERSION)

logging.getLogger('werkzeug').setLevel(logging.ERROR)

app = Flask(__name__)
app.config.from_object(config)

LOGGER.info('Configurado Flask')

CORS(app)
LOGGER.info('Configurado Ext Flask CORS')

RequestID(app)
LOGGER.info('Configurado FlaskRequestId')

app.register_blueprint(notification.api)

LOGGER.info('Registrados blueprints')

@app.after_request
def after_request(response):
    response.headers.add('X-Request-ID', current_request_id())
    return response
