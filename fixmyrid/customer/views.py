import math

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import VehicleForm, FindMechanicForm
from .models import Vehicle
from mechanic.models import MechanicProfile
from services.models import ProblemCategory
from bookings.models import ServiceRequest


def customer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_customer():
            messages.error(request, "Please login as a customer to continue.")
            return redirect('accounts:login')
        return view_func(request, *args, **kwargs)
    return wrapper


def haversine_km(lat1, lon1, lat2, lon2):
    if None in (lat1, lon1, lat2, lon2):
        return None
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2)
    c = 2 * math.asin(math.sqrt(a))
    return round(R * c, 1)


@login_required
@customer_required
def dashboard(request):
    recent_requests = ServiceRequest.objects.filter(customer=request.user).order_by('-booking_date')[:5]
    vehicles_count = Vehicle.objects.filter(customer=request.user).count()
    active_count = ServiceRequest.objects.filter(customer=request.user).exclude(
        status__in=['completed', 'cancelled']).count()
    completed_count = ServiceRequest.objects.filter(customer=request.user, status='completed').count()
    context = {
        'recent_requests': recent_requests,
        'vehicles_count': vehicles_count,
        'active_count': active_count,
        'completed_count': completed_count,
    }
    return render(request, 'customer/dashboard.html', context)


@login_required
@customer_required
def add_vehicle(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.customer = request.user
            vehicle.save()
            messages.success(request, "Vehicle added successfully.")
            next_url = request.POST.get('next') or 'customer:find_mechanic'
            return redirect(next_url)
    else:
        form = VehicleForm()
    return render(request, 'customer/add_vehicle.html', {'form': form})


@login_required
@customer_required
def find_mechanic(request):
    vehicles = Vehicle.objects.filter(customer=request.user)
    problems = ProblemCategory.objects.all()

    if request.method == 'POST':
        location = request.POST.get('location')
        latitude = request.POST.get('latitude') or None
        longitude = request.POST.get('longitude') or None
        vehicle_id = request.POST.get('vehicle')
        problem_id = request.POST.get('problem')
        radius_km = request.POST.get('radius_km') or 10

        if not vehicle_id:
            messages.error(request, "Please select a vehicle.")
        elif not problem_id:
            messages.error(request, "Please select a problem type.")
        else:
            request.session['search'] = {
                'location': location,
                'latitude': float(latitude) if latitude else None,
                'longitude': float(longitude) if longitude else None,
                'vehicle_id': int(vehicle_id),
                'problem_id': int(problem_id),
                'radius_km': int(radius_km),
            }
            return redirect('customer:mechanic_list')

    return render(request, 'customer/find_mechanic.html', {'vehicles': vehicles, 'problems': problems})


@login_required
@customer_required
def mechanic_list(request):
    search = request.session.get('search')
    if not search:
        messages.info(request, "Please tell us your location, vehicle and problem first.")
        return redirect('customer:find_mechanic')

    mechanics = MechanicProfile.objects.filter(verified=True).select_related('user')
    lat = search.get('latitude')
    lon = search.get('longitude')
    radius = search.get('radius_km', 10)

    results = []
    for m in mechanics:
        distance = haversine_km(lat, lon, m.latitude, m.longitude)
        if distance is None or distance <= radius:
            results.append({'mechanic': m, 'distance': distance})

    results.sort(key=lambda r: (r['distance'] is None, r['distance'] or 0))

    vehicle = get_object_or_404(Vehicle, pk=search['vehicle_id'], customer=request.user)
    problem = get_object_or_404(ProblemCategory, pk=search['problem_id'])

    context = {
        'results': results,
        'vehicle': vehicle,
        'problem': problem,
        'location': search.get('location'),
        'radius_km': radius,
    }
    return render(request, 'customer/mechanic_list.html', context)


@login_required
@customer_required
def booking_history(request):
    requests_qs = ServiceRequest.objects.filter(customer=request.user).select_related(
        'mechanic__user', 'vehicle').order_by('-booking_date')
    return render(request, 'customer/booking_history.html', {'requests': requests_qs})


@login_required
@customer_required
def profile(request):
    vehicles = Vehicle.objects.filter(customer=request.user)
    return render(request, 'customer/profile.html', {'vehicles': vehicles})
