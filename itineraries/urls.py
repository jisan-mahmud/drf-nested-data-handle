from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItineriesViewSet
router = DefaultRouter()
router.register('', ItineriesViewSet, basename='itineries')

urlpatterns = [
    path('', include(router.urls))
]
