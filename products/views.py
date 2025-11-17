from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated,IsAdminUser
from django.db.models import Q
from django.db import models
from .models import Product
from .serializers import ProductSerializer
from .permissions import IsAdminUserOnly
from .paginations import ProductPagination
from rest_framework import generics, status
from products.response import api_response
from rest_framework import status
from django.utils.timezone import now
from .models import Order
from .serializers import OrderSerializer
from products.permissions import IsAdminUserOnly
from products.models import Product
from django.db.models import F
from django.http import StreamingHttpResponse
from rest_framework.views import APIView


class ProductCreateAPIView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()
        return api_response(
            message="Product created successfully",
            data=ProductSerializer(product).data,
            status=status.HTTP_201_CREATED
        )


class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.filter(is_active=True).order_by('-id')
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    pagination_class = ProductPagination

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        return api_response(
            message="Products fetched successfully",
            data=response.data,
            status=status.HTTP_200_OK
        )

class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    lookup_field = "id"

    def retrieve(self, request, *args, **kwargs):
        product = self.get_object()
        return api_response(
            message="Product details fetched",
            data=ProductSerializer(product).data,
            status=status.HTTP_200_OK
        )


class ProductUpdateAPIView(generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsAdminUserOnly]
    lookup_field = "id"

    def update(self, request, *args, **kwargs):
        serializer = self.get_serializer(self.get_object(), data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()

        return api_response(
            message="Product updated successfully",
            data=ProductSerializer(product).data,
            status=status.HTTP_200_OK
        )


class ProductDeleteAPIView(generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsAdminUserOnly]
    lookup_field = "id"

    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        product.delete()
        return api_response(
            message="Product deleted successfully",
            data=None,
            status=status.HTTP_200_OK
        )

class ProductSearchAPIView(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    def list(self, request, *args, **kwargs):
        q = request.query_params.get("q", "")
        queryset = Product.objects.filter(
            Q(name__icontains=q) |
            Q(category__name__icontains=q)
        )
        serializer = self.get_serializer(queryset, many=True)

        return api_response(
            message="Search results",
            data=serializer.data,
            status=status.HTTP_200_OK
        )



class LowStockProductsAPIView(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def list(self, request, *args, **kwargs):
        queryset = Product.objects.filter(stock_quantity__lte=F("low_stock_threshold"))
        serializer = self.get_serializer(queryset, many=True)

        return api_response(
            message="Low stock products fetched",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    
class OrderCreateAPIView(generics.CreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save(user=request.user)

        return api_response(
            message="Order created successfully",
            data=OrderSerializer(order).data,
            status=status.HTTP_201_CREATED
        )



class UserOrdersAPIView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def list(self, request, *args, **kwargs):
        queryset = Order.objects.filter(user=request.user).order_by("-id")
        serializer = self.get_serializer(queryset, many=True)

        return api_response(
            message="User orders fetched successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    

class OrderDetailAPIView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "id"

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        order = self.get_object()
        return api_response(
            message="Order details fetched",
            data=OrderSerializer(order).data,
            status=status.HTTP_200_OK
        )



class UpdateOrderStatusAPIView(generics.UpdateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsAdminUserOnly]
    queryset = Order.objects.all()
    lookup_field = "id"

    def patch(self, request, *args, **kwargs):
        order = self.get_object()
        new_status = request.data.get("status")

        # Prevent status update after delivery
        if order.status == "delivered":
            return api_response("Order already delivered", None, status.HTTP_400_BAD_REQUEST)

        # Deduct stock only on confirmation
        if new_status == "confirmed":
            for item in order.items.all():
                if item.product.stock_quantity < item.quantity:
                    return api_response(
                        f"Not enough stock for {item.product.name}",
                        None,
                        status.HTTP_400_BAD_REQUEST
                    )
            for item in order.items.all():
                Product.objects.filter(id=item.product.id).update(
                    stock_quantity=F("stock_quantity") - item.quantity
                )

        # When order is delivered → update delivery time + DailySales
        if new_status == "delivered":
            order.delivered_at = now()

            today = now().date()

            # Calculate stats — only for today's delivered orders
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

            # Update daily analytics table
            DailySales.objects.update_or_create(
                date=today,
                defaults={
                    "total_orders": total_orders,
                    "total_revenue": total_revenue,
                    "total_items_sold": total_items_sold,
                    "average_order_value": avg_order_value
                }
            )

        order.status = new_status
        order.save()

        return api_response(
            message="Order status updated successfully",
            data=OrderSerializer(order).data,
            status=status.HTTP_200_OK
        )

class AdminOrderListAPIView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsAdminUserOnly]

    def list(self, request, *args, **kwargs):
        queryset = Order.objects.all().order_by("-id")
        serializer = self.get_serializer(queryset, many=True)

        return api_response(
            message="All orders fetched successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )


class CancelOrderAPIView(generics.DestroyAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "id"

    def destroy(self, request, *args, **kwargs):
        order = self.get_object()

        if order.status != "pending":
            return api_response(
                message="Only pending orders can be cancelled",
                data=None,
                status=status.HTTP_400_BAD_REQUEST
            )

        order.status = "cancelled"
        order.save()

        return api_response(
            message="Order cancelled successfully",
            data=OrderSerializer(order).data,
            status=status.HTTP_200_OK
        )
    

class OrderExportCSVAPIView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        rows = []
        rows.append("ID,User,Status,TotalAmount\n")

        for o in Order.objects.all():
            rows.append(f"{o.id},{o.user},{o.status},{o.total_amount},{o.updated_at}\n")

        response = StreamingHttpResponse(rows, content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'
        return response