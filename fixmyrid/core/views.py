from django.shortcuts import render
from services.models import ProblemCategory, Service


def home(request):
    problems = ProblemCategory.objects.all()[:8]
    context = {'problems': problems}
    return render(request, 'home.html', context)


def about(request):
    return render(request, 'about.html')


def services_page(request):
    services = Service.objects.all()
    problems = ProblemCategory.objects.all()
    return render(request, 'services.html', {'services': services, 'problems': problems})


def contact(request):
    if request.method == 'POST':
        from django.contrib import messages
        messages.success(request, "Thanks for reaching out! Our team will get back to you shortly.")
    return render(request, 'contact.html')


def faqs(request):
    return render(request, 'faqs.html')
