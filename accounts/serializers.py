# accounts/serializers.py

from rest_framework import serializers
from .models import UserProfile
from django.contrib.auth.hashers import make_password

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = UserProfile
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        return UserProfile.objects.create(**validated_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["username", "email", "phone", "address", "city", "state", "pincode", "user_type"]
        read_only_fields = ["username", "user_type"]

    extra_kwargs = {
            "email": {"required": False},
            "phone": {"required": False},
            "address": {"required": False},
            "city": {"required": False},
            "state": {"required": False},
            "pincode": {"required": False},
            # user_type is required
            "user_type": {"required": True},
        }