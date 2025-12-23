from rest_framework import serializers
from .models import Itineraries, Attractions
import json

class AttractionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attractions
        fields = ['name', 'description', 'image']

class ItinerariesSerializer(serializers.ModelSerializer):
    attractions = serializers.CharField()
    
    class Meta:
        model = Itineraries
        fields = ['name', 'attractions']
    
    def validate_attractions(self, value):
        try:
            attractions_data = json.loads(value)
            serializer = AttractionSerializer(data=attractions_data, many=True)
            if serializer.is_valid():
                return serializer.validated_data
            else:
                raise serializers.ValidationError(serializer.errors)
        except json.JSONDecodeError:
            raise serializers.ValidationError("Invalid JSON format for attractions")
        
    def create(self, validated_data):
        attractions = validated_data.pop('attractions')
        itinerary = Itineraries.objects.create(**validated_data)
        
        for attraction in attractions:
            Attractions.objects.create(itinerary=itinerary, **attraction)
            
        return itinerary
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['attractions'] = AttractionSerializer(instance.attractions.all(), many=True).data
        return data