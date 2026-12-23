from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import HealthSerializer


class HealthCheckView(APIView):
    def get(self, request):
        payload = {
            "status": "ok",
            "service": "HireLens API",
        }
        serializer = HealthSerializer(payload)
        return Response({
            "success": True,
            "data": serializer.data,
        })