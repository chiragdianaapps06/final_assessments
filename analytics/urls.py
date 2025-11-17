from django.urls import path
from .views import (
    LogCreateAPIView,
    LogListAPIView,
    UserActivityLogsAPIView,
)

urlpatterns = [
    path("", LogListAPIView.as_view()),
    path("create/", LogCreateAPIView.as_view()),
    path("user/<int:userId>/", UserActivityLogsAPIView.as_view()),
]
