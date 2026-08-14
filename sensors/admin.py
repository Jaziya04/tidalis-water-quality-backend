from django.contrib import admin
from .models import SensorReading

@admin.register(SensorReading)
class SensorReadingAdmin(admin.ModelAdmin):
    list_display = ('id', 'device_id', 'temperature', 'ph', 'timestamp')
    list_filter = ('device_id',)
    ordering = ('-timestamp',)
