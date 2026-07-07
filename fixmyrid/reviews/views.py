from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ReviewForm
from bookings.models import ServiceRequest


@login_required
def add_review(request, booking_id):
    booking = get_object_or_404(ServiceRequest, pk=booking_id, customer=request.user)
    if booking.status != 'completed':
        messages.error(request, "You can only review a completed service.")
        return redirect('customer:booking_history')
    if hasattr(booking, 'review'):
        messages.info(request, "You have already reviewed this service.")
        return redirect('customer:booking_history')

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.customer = request.user
            review.mechanic = booking.mechanic
            review.service_request = booking
            review.save()
            messages.success(request, "Thanks for your feedback!")
            return redirect('customer:booking_history')
    else:
        form = ReviewForm()

    return render(request, 'reviews/add_review.html', {'form': form, 'booking': booking})
