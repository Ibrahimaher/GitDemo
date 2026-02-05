from rest_framework import serializers

from user.models import (
    User,
)


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(max_length=128, write_only=True, required=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "phone",
            "password",
            "type",
        ]

    def save(self, **kwargs) -> User:
        password = self.validated_data["password"]
        user = super().save(**kwargs)
        user.set_password(password)
        user.save()
        return user
