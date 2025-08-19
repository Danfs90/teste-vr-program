import logging
import sys

from logging import StreamHandler
from logging.handlers import RotatingFileHandler
from flask_log_request_id import RequestIDLogFilter

LOGGER = logging.getLogger(__name__)

def config_base_logger(file_name='logs/app.log',
                       line_format='[%(asctime)s %(request_id)s] %(name)s %(levelname)s: %(message)s',
                       max_bytes=(100 * 1024 * 1024),
                       num_backups=5):

    console = StreamHandler(stream=sys.stdout)
    console.addFilter(RequestIDLogFilter())

    file = RotatingFileHandler(filename=file_name,
                               maxBytes=max_bytes,
                               backupCount=num_backups,
                               encoding="UTF-8")

    logging.basicConfig(format=line_format,
                        level=logging.INFO,
                        handlers=[console, file])






