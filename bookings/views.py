from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import Appointment

# Register view
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('booking')
    else:
        form = UserCreationForm()
    return render(request, 'bookings/register.html', {'form': form})

# Login view
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next') or 'booking'
            return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(request, 'bookings/login.html', {'form': form})

# Booking view
@login_required
def booking(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.save()
            return redirect('confirmation')
    else:
        form = AppointmentForm()
    return render(request, 'bookings/booking.html', {'form': form})

# Confirmation view
@login_required
def confirmation(request):
    appointment = Appointment.objects.filter(patient=request.user).last()
    return render(request, 'bookings/confirmation.html', {'appointment': appointment})