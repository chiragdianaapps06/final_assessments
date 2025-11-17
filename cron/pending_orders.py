import datetime
from django.utils.timezone import now
from django.db.models import Sum, F
from products.models import Order
from analytics.utils.logger import log_action

def pending_order_reminder():
    threshold = now() - datetime.timedelta(hours=24)

    pending_orders = Order.objects.filter(
        status="pending",
        created_at__lte=threshold
    )

    count = pending_orders.count()

    log_action(None, "CRON_PENDING_ORDER_REMINDER", f"Pending orders={count}")

    print(f"[CRON] Found {count} pending orders")