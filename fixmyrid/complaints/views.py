from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import ComplaintForm
from .models import Complaint


@login_required
def raise_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST, customer=request.user)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.customer = request.user
            if complaint.service_request:
                complaint.mechanic = complaint.service_request.mechanic
            complaint.save()
            messages.success(request, "Your complaint has been submitted. Our admin team will review it shortly.")
            return redirect('complaints:my_complaints')
    else:
        form = ComplaintForm(customer=request.user)
    return render(request, 'complaints/raise_complaint.html', {'form': form})


@login_required
def my_complaints(request):
    complaints = Complaint.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'complaints/my_complaints.html', {'complaints': complaints})
