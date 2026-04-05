from rest_framework import serializers
from .models import User
from django.contrib.auth.hashers import make_password 


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }


    def create(self,validated_data):
        password = validated_data.pop('password')

        user = User(**validated_data)
        user.set_password(password)

        user.role = "VIEWER"

        user.save()
        return user
    