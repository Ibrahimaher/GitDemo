from django.urls import path

from user.apis import (
    RegisterApi,
    GetWeatherDataApi,
    MyTokenObtainLoginView
)

app_name = "user"

urlpatterns = [
    path("register/", RegisterApi.as_view(), name="register"),
    path("login/", MyTokenObtainLoginView.as_view(), name="login"),

    #path("weather/", GetWeatherDataApi.as_view(), name="weather"),
]
