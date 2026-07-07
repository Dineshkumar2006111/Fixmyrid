from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import BookingForm
from .models import ServiceRequest
from customer.models import Vehicle
from mechanic.models import MechanicProfile
from services.models import ProblemCategory
from notifications.utils import send_booking_notification


@login_required
def book_mechanic(request, mechanic_id):
    if not request.user.is_customer():
        messages.error(request, "Only customers can book a mechanic.")
        return redirect('home')

    mechanic = get_object_or_404(MechanicProfile, pk=mechanic_id, verified=True)
    search = request.session.get('search')
    if not search:
        messages.info(request, "Please search for a mechanic first.")
        return redirect('customer:find_mechanic')

    vehicle = get_object_or_404(Vehicle, pk=search['vehicle_id'], customer=request.user)
    problem = get_object_or_404(ProblemCategory, pk=search['problem_id'])

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.mechanic = mechanic
            booking.vehicle = vehicle
            booking.problem = problem
            booking.location = search.get('location', '')
            booking.latitude = search.get('latitude')
            booking.longitude = search.get('longitude')
            booking.save()
            send_booking_notification(booking, event='requested')
            messages.success(request, "Booking request sent! The mechanic will respond shortly.")
            return redirect('bookings:booking_detail', pk=booking.pk)
    else:
        form = BookingForm()

    context = {
        'mechanic': mechanic,
        'vehicle': vehicle,
        'problem': problem,
        'location': search.get('location'),
        'form': form,
    }
    return render(request, 'bookings/book_mechanic.html', context)


@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(ServiceRequest, pk=pk)
    if request.user.is_customer() and booking.customer_id != request.user.id:
        messages.error(request, "You don't have access to this booking.")
        return redirect('customer:dashboard')
    if request.user.is_mechanic() and booking.mechanic.user_id != request.user.id:
        messages.error(request, "You don't have access to this booking.")
        return redirect('mechanic:dashboard')
    return render(request, 'bookings/booking_detail.html', {'booking': booking})


@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(ServiceRequest, pk=pk, customer=request.user)
    if booking.status in ['pending', 'accepted']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, "Booking cancelled.")
    else:
        messages.error(request, "This booking can no longer be cancelled.")
    return redirect('customer:booking_history')
