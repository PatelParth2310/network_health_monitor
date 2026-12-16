from django.db import models

class Device(models.Model):
    DEVICE_TYPES = [
        ('Router', 'Router'),
        ('Switch', 'Switch'),
        ('Server', 'Server'),
        ('Firewall', 'Firewall'),
    ]

    device_name = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField(unique=True)
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPES)
    vendor = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    email_sent = models.BooleanField(default=False)

    last_seen = models.DateTimeField(null=True, blank=True)
    last_offline = models.DateTimeField(null=True, blank=True)
    uptime_percent = models.FloatField(default=0)

    def __str__(self):
        return f"{self.device_name} ({self.ip_address})"


class DeviceHistory(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE)
    status = models.CharField(max_length=20)
    latency = models.CharField(max_length=20)
    event_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device.device_name} - {self.status}"