from products.models import Product
from analytics.utils.logger import log_action
from django.db.models import  F
def low_stock_alert():
    low_stock_products = Product.objects.filter(
        stock_quantity__lte=F("low_stock_threshold")
    )

    count = low_stock_products.count()

    # Log it
    log_action(None, "CRON_LOW_STOCK_ALERT", f"Low stock products={count}")

    print(f"[CRON] Low stock alert: {count} products")