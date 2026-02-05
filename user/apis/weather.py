from rest_framework.permissions import IsAuthenticated
import requests
from django.http import JsonResponse
from rest_framework.generics import (
    CreateAPIView,
    DestroyAPIView,
    UpdateAPIView,
    ListAPIView,
    RetrieveAPIView,
)
from rest_framework.response import Response


class GetWeatherDataApi(ListAPIView):
    permission_classes = [IsAuthenticated]

    def get_temperature_message(self, temp):
        if 10 <= temp <= 30:
            return (
                "For Moderate Temperatures (10°C-30°C):\n\n"
                "- Comfortable Clothing: In this temperature range, opt for comfortable and breathable clothing. Choose fabrics that suit your preference and consider layering for versatility.\n\n"
                "- Sun Protection: Even in moderate temperatures, it's essential to protect your skin from UV rays. Wear sunscreen and sunglasses when spending time outdoors.\n\n"
                "- Stay Hydrated: Staying hydrated is crucial. Drink an adequate amount of water to keep yourself refreshed and healthy."
            )
        elif -20 <= temp < 10:
            return (
                "For Cold Temperatures (1°C-10°C):\n\n"
                "- Layering: Layering your clothing allows you to add or remove layers as needed to regulate your body temperature. Start with a moisture-wicking base layer to keep sweat away from your skin, add an insulating layer for warmth, and finish with a waterproof and windproof outer layer.\n\n"
                "- Insulated Jacket, Hat, Gloves, and Scarf: These items are essential for retaining body heat. A good-quality insulated jacket and accessories like a hat, gloves, and scarf help protect your extremities and keep you warm.\n\n"
                "- Moisture-Wicking Fabrics: Moisture-wicking fabrics, often found in sports or thermal wear, pull sweat away from your skin, keeping you dry and preventing chilling due to damp clothing."
            )
        elif 30 < temp <= 40:
            return (
                "For Hot Temperatures (30°C-40°C):\n\n"
                "- Loose, Breathable Clothing: Opt for loose-fitting clothing that allows air to circulate around your body, promoting cooling through evaporation. Natural fabrics like cotton are breathable and can help keep you cool.\n\n"
                "- Sunscreen: Protect your skin from harmful UV rays by applying sunscreen. Sunglasses are also essential to shield your eyes from the sun's glare and harmful radiation.\n\n"
                "- Wide-Brimmed Hat and Sunglasses: A wide-brimmed hat offers shade to your face, neck, and shoulders, helping prevent sunburn and keeping you cooler.\n\n"
                "- Stay Hydrated: Drink plenty of water to prevent dehydration and heat-related illnesses. Sunglasses with UV protection help safeguard your eyes from harmful sun exposure."
            )
        else:
            return "Weather information not available for this temperature range."

    def get_weather_data(self):
        user = self.request.user
        #city = user.city
        api_url = f"http://api.openweathermap.org./data/2.5/weather?appid=0c42f7f6b53b244c78a418f4f181282a&units=metric&q={city}"
        response = requests.get(api_url)

        if response.status_code == 200:
            return response.json()
        else:
            return None

    def clean_weather_data(self, data):
        keys_to_delete = ["visibility", "wind", "dt", "clouds", "sys", "base", "coord"]
        for key in keys_to_delete:
            data.pop(key, None)

    def list(self, request, *args, **kwargs):
        weather_data = self.get_weather_data()
        if weather_data:
            weather = weather_data["weather"][0]
            icon = weather["icon"]
            icon_url = "https://openweathermap.org/img/wn/" + icon + "@2x.png"
            weather_data["icon_url"] = icon_url
            weather_message = self.get_temperature_message(weather_data["main"]["temp"])
            weather_data["temperature_message"] = weather_message
            self.clean_weather_data(weather_data)
            return Response([weather_data])
        else:
            return Response([])
