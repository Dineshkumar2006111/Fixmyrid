from django.core.management.base import BaseCommand
from services.models import ProblemCategory, Service


PROBLEMS = [
    ('Bike Not Starting', 'bi-lightning-charge'),
    ('Car Not Starting', 'bi-car-front'),
    ('Flat Tyre', 'bi-circle'),
    ('Battery Problem', 'bi-battery-half'),
    ('Engine Heating', 'bi-thermometer-high'),
    ('Fuel Empty', 'bi-fuel-pump'),
    ('Brake Issue', 'bi-exclamation-octagon'),
    ('Chain Problem', 'bi-link-45deg'),
    ('Clutch Issue', 'bi-gear'),
    ('Accident Support', 'bi-cone-striped'),
    ('General Service', 'bi-tools'),
]

SERVICES = [
    ('Roadside Breakdown Assistance', 'On-the-spot repair for breakdowns wherever you are stranded.', 'bi-truck', 299),
    ('Flat Tyre Replacement', 'Quick puncture repair or spare tyre fitting at your location.', 'bi-circle', 149),
    ('Battery Jumpstart / Replacement', 'Jumpstart or on-site battery replacement for bikes and cars.', 'bi-battery-charging', 199),
    ('Engine Diagnostics', 'Complete engine check-up to identify heating or performance issues.', 'bi-cpu', 349),
    ('Fuel Delivery', 'Emergency fuel delivery when you run out on the road.', 'bi-fuel-pump', 99),
    ('General Vehicle Service', 'Routine maintenance and multi-point inspection.', 'bi-wrench-adjustable', 499),
]


class Command(BaseCommand):
    help = 'Seed the database with default problem categories and services'

    def handle(self, *args, **options):
        for name, icon in PROBLEMS:
            obj, created = ProblemCategory.objects.get_or_create(name=name, defaults={'icon': icon})
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created problem category: {name}'))

        for title, desc, icon, price in SERVICES:
            obj, created = Service.objects.get_or_create(
                title=title, defaults={'description': desc, 'icon': icon, 'base_price': price}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created service: {title}'))

        self.stdout.write(self.style.SUCCESS('Seed data loaded successfully.'))
