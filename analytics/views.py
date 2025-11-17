from django.shortcuts import render
from rest_framework import generics
from analytics.models import ActivityLog
from analytics.serializer import ActivityLogSerializer
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from django.utils.dateparse import parse_datetime

class LogCreateAPIView(generics.CreateAPIView):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAdminUser]


class LogListAPIView(generics.ListAPIView):
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAdminUser]

    def get_queryset(self):
        qs = ActivityLog.objects.all().order_by("-timestamp")

        action = self.request.query_params.get("action")
        user_id = self.request.query_params.get("user_id")
        entity_type = self.request.query_params.get("entity_type")
        date_from = self.request.query_params.get("date_from")
        date_to = self.request.query_params.get("date_to")

        if action:
            qs = qs.filter(action=action)
        if user_id:
            qs = qs.filter(user_id=user_id)
        if entity_type:
            qs = qs.filter(entity_type=entity_type)
        if date_from:
            qs = qs.filter(timestamp__gte=date_from)
        if date_to:
            qs = qs.filter(timestamp__lte=date_to)

        return qs
    
class UserActivityLogsAPIView(generics.ListAPIView):
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ActivityLog.objects.filter(user_id=self.kwargs["userId"]).order_by("-timestamp")

