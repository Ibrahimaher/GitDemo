from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.generics import (
    CreateAPIView,
    DestroyAPIView,
    UpdateAPIView,
    ListAPIView,
    RetrieveAPIView,
)
from user.serializers import (
    LoginTokenSerializer,
)


class MyTokenObtainLoginView(TokenObtainPairView):
    serializer_class = LoginTokenSerializer
