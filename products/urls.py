from django.urls import path
from .views import (
    ProductCreateAPIView,
    ProductListAPIView,
    ProductDetailAPIView,
    ProductUpdateAPIView,
    ProductDeleteAPIView,
    ProductSearchAPIView,
    LowStockProductsAPIView,
    OrderCreateAPIView,
    UserOrdersAPIView,
    OrderDetailAPIView,
    UpdateOrderStatusAPIView,
    AdminOrderListAPIView,
    CancelOrderAPIView,
    OrderExportCSVAPIView
)




urlpatterns = [
    path('', ProductListAPIView.as_view()),
    path('create/', ProductCreateAPIView.as_view()),
    path('<int:id>/', ProductDetailAPIView.as_view()),
    path('<int:id>/update/', ProductUpdateAPIView.as_view()),
    path('<int:id>/delete/', ProductDeleteAPIView.as_view()),
    path('search/', ProductSearchAPIView.as_view()),
    path('low-stock/', LowStockProductsAPIView.as_view()),
    path("order/", OrderCreateAPIView.as_view()),
    path("order/my/", UserOrdersAPIView.as_view()),
    path("order/<int:id>/", OrderDetailAPIView.as_view()),
    path("order/<int:id>/status/", UpdateOrderStatusAPIView.as_view()),
    path("order/admin/all/", AdminOrderListAPIView.as_view()),
    path("order/<int:id>/cancel/", CancelOrderAPIView.as_view()),
    path("order/export/", OrderExportCSVAPIView.as_view(), name="orders-export"),
]
