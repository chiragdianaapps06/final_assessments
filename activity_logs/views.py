from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from products.models import Product, Order, OrderItem
from accounts.models import UserProfile
from django.utils.timezone import now
from django.db.models import Sum
from activity_logs.models import DailySales
from products.permissions import IsAdminUserOnly
from django.db import models
from rest_framework import status
from django.db.models.functions import TruncDay, TruncWeek, TruncMonth

class DashboardAnalyticsAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def get(self, request):
        today = now().date()

        total_orders = Order.objects.count()
        total_revenue = Order.objects.aggregate(total=Sum("total_amount"))["total"] or 0
        pending_orders = Order.objects.filter(status="pending").count()
        delivered_orders = Order.objects.filter(status="delivered").count()
        total_customers = UserProfile.objects.count()
        active_products = Product.objects.filter(is_active=True).count()
        low_stock_products = Product.objects.filter(stock_quantity__lte=models.F("low_stock_threshold")).count()

        today_orders = Order.objects.filter(ordered_at__date=today).count()
        today_revenue = Order.objects.filter(ordered_at__date=today).aggregate(total=Sum("total_amount"))["total"] or 0

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Dashboard analytics fetched",
            "data": {
                "total_orders": total_orders,
                "total_revenue": total_revenue,
                "pending_orders": pending_orders,
                "delivered_orders": delivered_orders,
                "total_customers": total_customers,
                "active_products": active_products,
                "low_stock_products": low_stock_products,
                "today_orders": today_orders,
                "today_revenue": today_revenue
            }
        })



class SalesAnalyticsAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def get(self, request):
        analytics_type = request.GET.get("type", "daily")

        queryset = Order.objects.filter(status="delivered")

        if analytics_type == "daily":
            data = queryset.annotate(period=TruncDay("delivered_at"))
        elif analytics_type == "weekly":
            data = queryset.annotate(period=TruncWeek("delivered_at"))
        else:
            data = queryset.annotate(period=TruncMonth("delivered_at"))

        data = data.values("period").annotate(
            total_orders=Sum("total_amount"),
            total_revenue=Sum("total_amount")
        ).order_by("period")

        return Response({"status": status.HTTP_200_OK, "message": "Sales analytics", "data": list(data)})



class TopSellingProductsAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def get(self, request):
        data = (
            OrderItem.objects
            .filter(order__status="delivered")
            .values("product__name")
            .annotate(total_sold=Sum("quantity"))
            .order_by("-total_sold")[:10]
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Top selling products fetched",
            "data": list(data)
        })


class RevenueTrendAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def get(self, request):
        data = DailySales.objects.all().order_by("date").values(
            "date", "total_revenue", "total_orders"
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Revenue trend",
            "data": list(data)
        })
class OrderStatusDistributionAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def get(self, request):
        statuses = (
            Order.objects
            .values("status")
            .annotate(count=models.Count("id"))
            .order_by("status")
        )

        return Response({
            "status": status.HTTP_200_OK,
            "message": "Order status distribution",
            "data": list(statuses)
        })
