from analytics.models import ActivityLog
from django.utils import timezone

def log_activity(request, action, entity_type=None, entity_id=None, details=None):
    user = request.user if request.user.is_authenticated else None
    
    ActivityLog.objects.create(
        user=user,
        username=user.username if user else "Anonymous",
        action=action,
        entity_type=entity_type,
        entity_id=str(entity_id) if entity_id else None,
        details=details or {},
        ip_address=request.META.get("REMOTE_ADDR"),
        user_agent=request.META.get("HTTP_USER_AGENT"),
        session_id=request.session.session_key,
    )


def log_action(user, action, message):
    """
    Log cron job actions without request object.
    """
    ActivityLog.objects.create(
        user=user,                               # None for cron
        username=user.username if user else "CRON",
        action=action,
        entity_type="cron_job",                  # Identify cron logs
        entity_id=None,
        details={"message": message},
        ip_address=None,
        user_agent="CRON-SERVICE",
        timestamp=timezone.now(),
        session_id=None
    )