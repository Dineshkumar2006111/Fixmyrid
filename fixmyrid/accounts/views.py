from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import CustomerRegisterForm, MechanicRegisterForm, ProfileUpdateForm
from .models import User
from mechanic.models import MechanicProfile


def register_choice(request):
    """Landing page to choose whether to register as Customer or Mechanic."""
    return render(request, 'accounts/register_choice.html')


def register_customer(request):
    if request.method == 'POST':
        form = CustomerRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to FixMyRide, {user.first_name or user.username}! Your account is ready.")
            return redirect('customer:dashboard')
    else:
        form = CustomerRegisterForm()
    return render(request, 'accounts/register_customer.html', {'form': form})


def register_mechanic(request):
    if request.method == 'POST':
        form = MechanicRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            MechanicProfile.objects.create(
                user=user,
                shop_name=form.cleaned_data['shop_name'],
                specialization=form.cleaned_data['specialization'],
                experience=form.cleaned_data['experience'],
                address=form.cleaned_data['address'],
                document=form.cleaned_data.get('document'),
            )
            login(request, user)
            messages.success(request, "Registration submitted! Our admin team will verify your documents soon.")
            return redirect('mechanic:dashboard')
    else:
        form = MechanicRegisterForm()
    return render(request, 'accounts/register_mechanic.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:redirect_after_login')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            return redirect('accounts:redirect_after_login')
        messages.error(request, "Invalid username or password. Please try again.")
    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('home')


@login_required
def redirect_after_login(request):
    user = request.user
    if user.is_superuser or user.is_admin_role():
        return redirect('admin_panel:dashboard')
    if user.is_mechanic():
        return redirect('mechanic:dashboard')
    return redirect('customer:dashboard')


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('accounts:redirect_after_login')
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, 'accounts/edit_profile.html', {'form': form})
