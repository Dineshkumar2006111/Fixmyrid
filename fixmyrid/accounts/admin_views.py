from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .models import User
from mechanic.models import MechanicProfile
from bookings.models import ServiceRequest
from complaints.models import Complaint
from services.models import Service, ProblemCategory


def admin_required(user):
    return user.is_authenticated and (user.is_superuser or user.is_admin_role())


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def dashboard(request):
    context = {
        'total_customers': User.objects.filter(role=User.Role.CUSTOMER).count(),
        'total_mechanics': MechanicProfile.objects.count(),
        'pending_mechanics': MechanicProfile.objects.filter(verified=False).count(),
        'total_bookings': ServiceRequest.objects.count(),
        'active_bookings': ServiceRequest.objects.exclude(status__in=['completed', 'cancelled']).count(),
        'open_complaints': Complaint.objects.filter(status='open').count(),
        'recent_bookings': ServiceRequest.objects.select_related('customer', 'mechanic').order_by('-booking_date')[:8],
    }
    return render(request, 'admin_panel/dashboard.html', context)


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def mechanic_approval(request):
    mechanics = MechanicProfile.objects.select_related('user').order_by('verified', '-id')
    return render(request, 'admin_panel/mechanic_approval.html', {'mechanics': mechanics})


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def verify_mechanic(request, pk):
    profile = get_object_or_404(MechanicProfile, pk=pk)
    profile.verified = True
    profile.save()
    messages.success(request, f"{profile.user.get_full_name() or profile.user.username} has been verified.")
    return redirect('admin_panel:mechanic_approval')


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def reject_mechanic(request, pk):
    profile = get_object_or_404(MechanicProfile, pk=pk)
    profile.verified = False
    profile.save()
    messages.warning(request, f"{profile.user.get_full_name() or profile.user.username} verification revoked/rejected.")
    return redirect('admin_panel:mechanic_approval')


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def customer_management(request):
    customers = User.objects.filter(role=User.Role.CUSTOMER).order_by('-created_at')
    return render(request, 'admin_panel/customer_management.html', {'customers': customers})


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def bookings_view(request):
    bookings = ServiceRequest.objects.select_related('customer', 'mechanic', 'vehicle').order_by('-booking_date')
    return render(request, 'admin_panel/bookings.html', {'bookings': bookings})


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def complaints_view(request):
    complaints = Complaint.objects.select_related('customer', 'mechanic').order_by('-created_at')
    return render(request, 'admin_panel/complaints.html', {'complaints': complaints})


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def resolve_complaint(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    complaint.status = 'resolved'
    complaint.save()
    messages.success(request, "Complaint marked as resolved.")
    return redirect('admin_panel:complaints')


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def reports(request):
    context = {
        'total_bookings': ServiceRequest.objects.count(),
        'completed': ServiceRequest.objects.filter(status='completed').count(),
        'cancelled': ServiceRequest.objects.filter(status='cancelled').count(),
        'pending': ServiceRequest.objects.filter(status='pending').count(),
        'total_revenue_jobs': ServiceRequest.objects.filter(status='completed').count(),
    }
    return render(request, 'admin_panel/reports.html', context)


@login_required
@user_passes_test(admin_required, login_url='accounts:login')
def manage_services(request):
    services = Service.objects.all()
    problems = ProblemCategory.objects.all()
    return render(request, 'admin_panel/manage_services.html', {'services': services, 'problems': problems})
