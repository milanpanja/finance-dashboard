from rest_framework import serializers
from .models import User
import re

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'first_name',
            'last_name',
            'email',
            'password',
            'role'
        ]
        extra_kwargs = {
            'password': {'write_only': True}
        }

    # ✅ Validate Email (unique + format)
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")

        return value.lower()

    # ✅ Validate Password (strong password)
    def validate_password(self, value):
        if len(value) < 6:
            raise serializers.ValidationError("Password must be at least 6 characters")

        # if not re.search(r'[A-Z]', value):
        #     raise serializers.ValidationError("Password must contain at least one uppercase letter")

        # if not re.search(r'[a-z]', value):
        #     raise serializers.ValidationError("Password must contain at least one lowercase letter")

        # if not re.search(r'[0-9]', value):
        #     raise serializers.ValidationError("Password must contain at least one number")

        return value

    # ✅ Validate Name Fields
    def validate_first_name(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("First name should contain only letters")
        return value

    def validate_last_name(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Last name should contain only letters")
        return value

    # ✅ Validate Role
    def validate_role(self, value):
        valid_roles = ['admin', 'analyst', 'viewer']
        if value not in valid_roles:
            raise serializers.ValidationError("Invalid role selected")
        return value

    # ✅ Create User
    def create(self, validated_data):
        return User.objects.create_user(
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            email=validated_data['email'],
            # username=validated_data['email'],  # important for Django auth
            password=validated_data['password'],
            role=validated_data['role']
        )
class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'role']
