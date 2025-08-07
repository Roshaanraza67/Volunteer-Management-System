from django.db import models
from django.utils import timezone

class Event(models.Model):
    """
    Model to store event information
    """
    name = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-date']

class Volunteer(models.Model):
    """
    Model to store volunteer information
    """
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    address = models.TextField()
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='volunteers')
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.full_name
    
    class Meta:
        ordering = ['-created_at']
