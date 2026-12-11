from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.http import JsonResponse

@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    return Response({
        "status": "healthy",
        "application": "DataPipeline",
        "version": "1.0.0",
    })

async def async_health_check(request):
    return JsonResponse({
        "status": "healthy",
        "application": "DataPipeline",
        "version": "1.0.0",
        "execution": "asynchronous",
    })