from django.contrib import admin # type: ignore
from .models import Event, Volunteer

# Register models for admin interface
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('date',)

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'event', 'created_at')
    search_fields = ('full_name', 'email', 'phone_number')
    list_filter = ('event', 'created_at')
