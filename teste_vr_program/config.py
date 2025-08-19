import os

APP_NAME = 'teste_vr_program'
APP_VERSION = '1.0.0'

BROKER_URL = os.environ.get('BROKER_URL', 'redis://localhost:6379/0')