from rest_framework import serializers
from .models import Itineraries, Attractions
import json

class AttractionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attractions
        fields = ['name', 'description', 'image']

class ItinerariesSerializer(serializers.ModelSerializer):
    attractions = serializers.CharField()
    attractions_image = serializers.ListField(child=serializers.ImageField(), required=False)
    
    class Meta:
        model = Itineraries
        fields = ['name', 'attractions', 'attractions_image']
    
    def validate_attractions(self, value):
        try:
            attractions_data = json.loads(value)
            return attractions_data  # Return raw data, not validated
        except json.JSONDecodeError:
            raise serializers.ValidationError("Invalid JSON format for attractions")
        
    def validate(self, attrs):
        attractions_images = attrs.pop('attractions_image', [])
        attractions_data = attrs.get('attractions', [])

        if attractions_images and len(attractions_images) != len(attractions_data):
            raise serializers.ValidationError("Number of images and attractions do not match")
        
        # Add images to attractions data
        for i, attraction in enumerate(attractions_data):
            if i < len(attractions_images):
                attraction['image'] = attractions_images[i]
        
        # Validate each attraction with images
        serializer = AttractionSerializer(data=attractions_data, many=True)
        if not serializer.is_valid():
            raise serializers.ValidationError({'attractions': serializer.errors})
        
        attrs['attractions'] = serializer.validated_data
        return attrs
        
    def create(self, validated_data):
        attractions = validated_data.pop('attractions')
        itinerary = Itineraries.objects.create(**validated_data)
        
        for attraction in attractions:
            Attractions.objects.create(itinerary=itinerary, **attraction)
            
        return itinerary
    
    def update(self, instance, validated_data):
        attractions_data = validated_data.pop('attractions', [])
        
        # Update itinerary fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Clear existing attractions and create new ones
        instance.attractions.all().delete()
        for attraction in attractions_data:
            Attractions.objects.create(itinerary=instance, **attraction)
            
        return instance
    
    def to_representation(self, instance):
        try:
            return {
                'name': instance.name,
                'attractions': AttractionSerializer(instance.attractions.all(), many=True).data
            }
        except Exception as e:
            raise serializers.ValidationError(f"Error serializing data: {str(e)}")