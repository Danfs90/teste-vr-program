import eventlet
eventlet.monkey_patch()

from teste_vr_program.tasks.celery_app import celery

if __name__ == "__main__":

    celery.worker_main([
        'worker',
        '--pool=eventlet',
        '--loglevel=INFO',
        '--concurrency=1',
        '-Q', 'default,fila.notificacao.entrada.danilo,fila.notificacao.retry.danilo,fila.notificacao.validacao.danilo'
    ])
