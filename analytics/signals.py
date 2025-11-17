from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from .utils.logger import log_activity

@receiver(user_logged_in)
def log_user_login(sender, user, request, **kwargs):
    log_activity(request, "login", entity_type="user", entity_id=user.id)

@receiver(user_logged_out)
def log_user_logout(sender, user, request, **kwargs):
    log_activity(request, "logout", entity_type="user", entity_id=user.id)
