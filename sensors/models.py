from django.db import models

class SensorReading(models.Model):
    device_id = models.CharField(max_length=100)
    temperature = models.FloatField()
    ph = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    turbidity = models.FloatField(null=True, blank=True, default=None)

    class Meta:
        ordering = ['-timestamp'] # Shows newest readings first

    def __str__(self):
        return f"{self.device_id} | pH: {self.ph} | Temp: {self.temperature}°C"


