from django.db import models

class Attractions(models.Model):
    itinerary = models.ForeignKey('Itineraries', on_delete=models.CASCADE, related_name='attractions')
    name = models.CharField(max_length=150)
    description = models.TextField()
    image = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.name
    
    
class Itineraries(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name
