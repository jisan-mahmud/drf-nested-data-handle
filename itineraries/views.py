from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Itineraries
from .serializers import ItinerariesSerializer
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser


class ItineriesViewSet(ModelViewSet):
    queryset = Itineraries.objects.all()
    serializer_class = ItinerariesSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]