import logging

from teste_vr_program.tasks.celery_app import celery

LOGGER = logging.getLogger(__name__)

@celery.task(name='fila.notificacao.entrada.danilo',bind=True,max_retries=5,default_retry_delay=60,ignore_result=True)
def send_notification(self, payload: dict):
    """Task para enviar notificações"""
    try:
        LOGGER.info("Processando notificação: %s", payload)

        from teste_vr_program.factory import notification_processor
        processor = notification_processor()
        processor.execute(payload)
    except Exception as exc:
        LOGGER.error("Erro ao processar notificação: %s", exc)
        self.retry(exc=exc, countdown=60)

@celery.task(name="fila.notificacao.validacao.danilo",bind=True,max_retries=5,default_retry_delay=60,ignore_result=True)
def validate_notification(self, payload: dict):
    """Task que valida notificações processadas"""
    try:
        LOGGER.info("Validando notificação: %s", payload)
        from teste_vr_program.factory import notification_tasks
        processor = notification_tasks()
        processor.execute(payload)
    except Exception as exc:
        LOGGER.error("Erro ao validar notificação: %s", exc)
        self.retry(exc=exc, countdown=60)

@celery.task(name="fila.notificacao.retry.danilo",bind=True,max_retries=5,default_retry_delay=60,ignore_result=True)
def process_retry_notification(self, payload: dict):
    """Task que processa notificações que falharam inicialmente"""
    try:
        LOGGER.info("Recebendo notificação da fila de retry: %s", payload)
        from teste_vr_program.factory import notification_retry_processor
        processor = notification_retry_processor(payload)
        processor.execute(payload)
    except Exception as exc:
        LOGGER.error("Erro ao processar retry notification: %s", exc)
        self.retry(exc=exc, countdown=60)

@celery.task(name="fila.notificacao.dlq.danilo",bind=True,max_retries=5,default_retry_delay=60,ignore_result=True)
def process_dlq_notification(self, payload: dict):
    """Task que processa notificações que foram para a DLQ"""
    try:
        LOGGER.info("Recebendo notificação da DLQ: %s", payload)
        from teste_vr_program.factory import notification_dlq
        processor = notification_dlq()
        processor.execute(payload)
    except Exception as exc:
        LOGGER.error("Erro ao processar DLQ notification: %s", exc)
        self.retry(exc=exc, countdown=60)