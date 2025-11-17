from django.urls import path
from .views import (
    DashboardAnalyticsAPIView,
    SalesAnalyticsAPIView,
    TopSellingProductsAPIView,
    RevenueTrendAPIView,
    OrderStatusDistributionAPIView
)

urlpatterns = [
    path("dashboard/", DashboardAnalyticsAPIView.as_view()),
    path("sales/", SalesAnalyticsAPIView.as_view()),
    path("products/top-selling/", TopSellingProductsAPIView.as_view()),
    path("revenue/", RevenueTrendAPIView.as_view()),
    path("orders/status-distribution/", OrderStatusDistributionAPIView.as_view()),
]
