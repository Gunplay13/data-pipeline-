from django.urls import path
from .views import health_check, async_health_check

urlpatterns = [
    path("health/", health_check, name="health-check"),
    path("async-health/", async_health_check, name="async-health-check"),
]