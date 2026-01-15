from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import psutil
import platform
from .models import SystemHealth


@api_view(['GET'])

def system_health(request):
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    status = "healthy"
    if cpu > 80 or memory > 80 or disk > 80:
        status = "warning"

    SystemHealth.objects.create(
    cpu_usage_percent=cpu,
    memory_usage_percent=memory,
    disk_usage_percent=disk,
    status=status
)


    entry = SystemHealth.objects.create(
        cpu_usage_percent=cpu,
        memory_usage_percent=memory,
        disk_usage_percent=disk,
        status=status
    )

    return Response({
        "cpu_usage_percent": cpu,
        "memory_usage_percent": memory,
        "disk_usage_percent": disk,
        "status": status
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def latest_system_health(request):
    latest = SystemHealth.objects.order_by('-created_at').first()

    if not latest:
        return Response({"message": "No data available"})

    return Response({
        "cpu_usage_percent": latest.cpu_usage_percent,
        "memory_usage_percent": latest.memory_usage_percent,
        "disk_usage_percent": latest.disk_usage_percent,
        "status": latest.status,
        "timestamp": latest.created_at
    })