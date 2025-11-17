from analytics.utils.logger import log_action
import datetime
from django.utils.timezone import now
from django.db.models import Sum, F
from products.models import Product,Order, OrderItem
from analytics.models import DailySales

def daily_sales_aggregation():
    today = now().date()

    total_orders = Order.objects.filter(
        status="delivered",
        delivered_at__date=today
    ).count()

    total_revenue = Order.objects.filter(
        status="delivered",
        delivered_at__date=today
    ).aggregate(total=Sum("total_amount"))["total"] or 0

    total_items_sold = OrderItem.objects.filter(
        order__status="delivered",
        order__delivered_at__date=today
    ).aggregate(total=Sum("quantity"))["total"] or 0

    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0

    DailySales.objects.update_or_create(
        date=today,
        defaults={
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "total_items_sold": total_items_sold,
            "average_order_value": avg_order_value,
        },
    )

    # Log in DB / File
    log_action(None, "CRON_DAILY_SALES", f"Revenue={total_revenue} Date={today}")

    print(f"[CRON] Aggregated sales for {today}: Revenue {total_revenue}")