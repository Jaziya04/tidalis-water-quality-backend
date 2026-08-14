from rest_framework import generics, status
from rest_framework.response import Response
from django.conf import settings
from .models import SensorReading
from .serializers import SensorReadingSerializer


class SensorReadingListCreateView(generics.ListCreateAPIView):
    queryset = SensorReading.objects.all().order_by('-timestamp')
    serializer_class = SensorReadingSerializer

    def create(self, request, *args, **kwargs):
        api_key = request.headers.get('X-API-KEY')
        if api_key != settings.DEVICE_API_KEY:
            return Response({"error": "Invalid API key"}, status=status.HTTP_401_UNAUTHORIZED)
        return super().create(request, *args, **kwargs)