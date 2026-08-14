from rest_framework import serializers
from .models import SensorReading

class SensorReadingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SensorReading
        fields = ['id', 'device_id', 'temperature', 'ph', 'timestamp']
        read_only_fields = ['id', 'timestamp']