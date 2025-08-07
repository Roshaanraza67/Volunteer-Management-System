from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .models import Event, Volunteer
from .forms import VolunteerForm, EventForm, LoginForm

def is_superuser(user):
    """
    Check if the user is a superuser
    """
    return user.is_superuser

def landing_page(request):
    """
    Render the landing page
    """
    return render(request, 'volunteers/landing.html')

def login_page(request):
    """
    Handle user login - only superusers are allowed
    """
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None and user.is_superuser:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid credentials or not a superuser.')
    else:
        form = LoginForm()
    
    return render(request, 'volunteers/login.html', {'form': form})

def logout_view(request):
    """
    Handle user logout
    """
    logout(request)
    return redirect('landing')

@login_required
@user_passes_test(is_superuser)
def dashboard(request):
    """
    Display superuser dashboard with latest volunteers
    """
    recent_volunteers = Volunteer.objects.all().order_by('-created_at')[:5]
    context = {
        'recent_volunteers': recent_volunteers,
    }
    return render(request, 'volunteers/dashboard.html', context)

@login_required
@user_passes_test(is_superuser)
def register_volunteer(request):
    """
    Handle volunteer registration
    """
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Volunteer registered successfully!')
            return redirect('all_volunteers')
    else:
        form = VolunteerForm()
    
    return render(request, 'volunteers/register_volunteer.html', {'form': form})

@login_required
@user_passes_test(is_superuser)
def create_event(request):
    """
    Handle event creation
    """
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event created successfully!')
            return redirect('all_events')
    else:
        form = EventForm()
    
    return render(request, 'volunteers/create_event.html', {'form': form})

@login_required
@user_passes_test(is_superuser)
def all_volunteers(request):
    """
    Display all volunteers AND DEL
    """
    if request.method == 'POST' and 'delete_volunteer' in request.POST:
        volunteer_id = request.POST.get('volunteer_id')
        volunteer = get_object_or_404(Volunteer, id=volunteer_id)
        volunteer.delete()
        messages.success(request, 'Volunteer deleted successfully.')
        return redirect('all_volunteers')
    volunteers = Volunteer.objects.all()
    return render(request, 'volunteers/all_volunteers.html', {'volunteers': volunteers})

@login_required
@user_passes_test(is_superuser)
def all_events(request):
    """
    Display all events
    """
    events = Event.objects.all()
    return render(request, 'volunteers/all_events.html', {'events': events})

@login_required
@user_passes_test(is_superuser)
def event_detail(request, event_id):
    """
    Display event details and its volunteers
    """
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST' and 'delete_event' in request.POST:
        event.delete()
        messages.success(request, 'Event deleted successfully.')
        return redirect('all_events')
    volunteers = event.volunteers.all()
    
    context = {
        'event': event,
        'volunteers': volunteers,
    }
    
    return render(request, 'volunteers/event_detail.html', context)
