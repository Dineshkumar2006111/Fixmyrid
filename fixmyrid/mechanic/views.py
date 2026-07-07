from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import MechanicProfileForm, AvailabilityForm
from .models import MechanicProfile
from bookings.models import ServiceRequest
from notifications.utils import send_booking_notification


def mechanic_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_mechanic():
            messages.error(request, "Please login as a mechanic to continue.")
            return redirect('accounts:login')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
@mechanic_required
def dashboard(request):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    new_requests = ServiceRequest.objects.filter(mechanic=profile, status='pending').order_by('-booking_date')
    todays_jobs = ServiceRequest.objects.filter(
        mechanic=profile
    ).exclude(status__in=['completed', 'cancelled', 'pending']).order_by('-booking_date')
    completed_jobs = ServiceRequest.objects.filter(mechanic=profile, status='completed').order_by('-booking_date')[:5]

    context = {
        'profile': profile,
        'new_requests': new_requests,
        'todays_jobs': todays_jobs,
        'completed_jobs': completed_jobs,
        'completed_count': ServiceRequest.objects.filter(mechanic=profile, status='completed').count(),
    }
    return render(request, 'mechanic/dashboard.html', context)


@login_required
@mechanic_required
def request_detail(request, pk):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    service_request = get_object_or_404(ServiceRequest, pk=pk, mechanic=profile)
    return render(request, 'mechanic/request_detail.html', {'req': service_request})


@login_required
@mechanic_required
def accept_request(request, pk):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    service_request = get_object_or_404(ServiceRequest, pk=pk, mechanic=profile)
    service_request.status = 'accepted'
    service_request.save()
    profile.status = MechanicProfile.Status.BUSY
    profile.save()
    send_booking_notification(service_request, event='accepted')
    messages.success(request, "Request accepted. Customer has been notified.")
    return redirect('mechanic:request_detail', pk=pk)


@login_required
@mechanic_required
def reject_request(request, pk):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    service_request = get_object_or_404(ServiceRequest, pk=pk, mechanic=profile)
    service_request.status = 'cancelled'
    service_request.save()
    messages.info(request, "Request rejected.")
    return redirect('mechanic:dashboard')


@login_required
@mechanic_required
def update_status(request, pk, new_status):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    service_request = get_object_or_404(ServiceRequest, pk=pk, mechanic=profile)
    valid_statuses = ['on_the_way', 'repairing', 'completed']
    if new_status in valid_statuses:
        service_request.status = new_status
        service_request.save()
        if new_status == 'completed':
            profile.status = MechanicProfile.Status.ONLINE
            profile.save()
            send_booking_notification(service_request, event='completed')
        messages.success(request, f"Status updated to {service_request.get_status_display()}.")
    return redirect('mechanic:request_detail', pk=pk)


@login_required
@mechanic_required
def my_jobs(request):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    jobs = ServiceRequest.objects.filter(mechanic=profile).order_by('-booking_date')
    return render(request, 'mechanic/my_jobs.html', {'jobs': jobs})


@login_required
@mechanic_required
def profile_view(request):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    if request.method == 'POST':
        form = MechanicProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('mechanic:profile')
    else:
        form = MechanicProfileForm(instance=profile)
    return render(request, 'mechanic/profile.html', {'form': form, 'profile': profile})


@login_required
@mechanic_required
def availability(request):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    if request.method == 'POST':
        form = AvailabilityForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, f"You are now {profile.get_status_display()}.")
            return redirect('mechanic:availability')
    else:
        form = AvailabilityForm(instance=profile)
    return render(request, 'mechanic/availability.html', {'form': form, 'profile': profile})


@login_required
@mechanic_required
def reviews_view(request):
    profile = get_object_or_404(MechanicProfile, user=request.user)
    reviews = profile.reviews.select_related('customer').order_by('-created_at')
    return render(request, 'mechanic/reviews.html', {'reviews': reviews, 'profile': profile})
