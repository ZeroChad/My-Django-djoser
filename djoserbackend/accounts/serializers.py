from rest_framework import serializers
from django.core import exceptions as django_exceptions
from django.contrib.auth.password_validation import validate_password
from rest_framework.settings import api_settings
from .models import CustomUser

class CustomUserSerializer(serializers.ModelSerializers):
    birthday = serializers.DateField(format="%y-%m-%d")

    class Meta:
        model = CustomUser
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "full_name",
            "role",
            "sex",
            "birthday",
            "age",
            "date_joined",
        ]
        read_only_fields =[
            "id",
            "full_name",
            "age",
            "date_joined",
            "email",
            "role",
            "sex",
            "birthday",
            "date_joined",
        ]

class CustomUserRegistrationSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
    birthday = serializers.DateField(format="%y-%m-%d", required=True)

    class Meta:
        model = CustomUser
        fields = [
            "email",
            "password",
            "first_name",
            "last_name",
            "role",
            "birthday",
            ]
    
    def validate(self, attrs):
      
        user_attrs = attrs.copy()
        user = self.Meta.model(**user_attrs)
        password = attrs.get("password")

        try:
            validate_password(password, user)
        except django_exceptions.ValidationError as e:
            serializer_errors = serializers.as_serializer_error(e)
            errors = serializer_errors[api_settings.NON_FIELD_ERRORS_KEY]
            if len(errors) == 1:
                raise serializers.ValidationError({"password": errors[0]})
            else:
                raise serializers.ValidationError({"password": errors})
        
        if self.Meta.model.objects.filter(email=attrs.get("email")).exists():
            raise serializers.ValidationError(
                "A user with that email already exists.")
        return super().validate(attrs)
        
    def create(self, validated_data):
        user = self.Meta.model(**validated_data)
        user.is_active = True
        user.set_password(validated_data["password"])
        user.save()
        return user