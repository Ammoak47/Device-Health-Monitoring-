from django.db import models

class SystemHealth(models.Model):
    cpu_usage_percent = models.FloatField()
    memory_usage_percent = models.FloatField()
    disk_usage_percent = models.FloatField()
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"CPU: {self.cpu_usage_percent}% | RAM: {self.memory_usage_percent}%"


