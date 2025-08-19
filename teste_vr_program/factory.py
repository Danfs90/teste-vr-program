
def notification_processor():
    """Factory para a classe NotificationProcessor"""
    from teste_vr_program.actions.notification import NotificationProcessor

    return NotificationProcessor()

def notification_retry_processor():
    """Factory para a classe RetryNotificationProcessor"""
    from teste_vr_program.actions.notification_retry import RetryNotificationProcessor

    return RetryNotificationProcessor()

def notification_tasks():
    """Factory para as tasks de notificação"""
    from teste_vr_program.actions.notification import NotificationProcessor

    return NotificationProcessor()

def notification_dlq():
    """Factory para a classe NotificationDLQ"""
    from teste_vr_program.actions.notification_dlq import DeadLetterQueueProcessor

    return DeadLetterQueueProcessor()