from django.core.mail import send_mail
from django.conf import settings


def send_booking_notification(service_request, event='requested'):
    """Send an email notification for key booking events.
    Uses the console email backend in development (prints to terminal).
    """
    customer = service_request.customer
    mechanic_user = service_request.mechanic.user

    subjects = {
        'requested': 'Booking Request Sent - FixMyRide',
        'accepted': 'Your Booking Was Accepted - FixMyRide',
        'completed': 'Service Completed - FixMyRide',
    }
    messages = {
        'requested': (
            f"Hi {customer.first_name or customer.username}, your service request "
            f"for '{service_request.problem}' has been sent to {service_request.mechanic.shop_name}. "
            f"We'll notify you once they respond."
        ),
        'accepted': (
            f"Good news! {service_request.mechanic.shop_name} has accepted your request "
            f"and is on the way to your location."
        ),
        'completed': (
            f"Your service request #{service_request.id} has been marked as completed. "
            f"Please rate your experience with {service_request.mechanic.shop_name}."
        ),
    }

    subject = subjects.get(event, 'FixMyRide Notification')
    message = messages.get(event, 'You have a new update on your booking.')
    recipient = customer.email

    if recipient:
        try:
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [recipient], fail_silently=True)
        except Exception:
            pass
