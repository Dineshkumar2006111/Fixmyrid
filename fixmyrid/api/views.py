from django.http import JsonResponse
from mechanic.models import MechanicProfile


def nearby_mechanics(request):
    """Lightweight JSON endpoint listing verified, online mechanics (for future mobile app use)."""
    mechanics = MechanicProfile.objects.filter(verified=True).select_related('user')
    data = [
        {
            'id': m.id,
            'shop_name': m.shop_name,
            'mechanic_name': m.user.get_full_name() or m.user.username,
            'specialization': m.specialization,
            'experience': m.experience,
            'rating': m.average_rating,
            'status': m.status,
            'latitude': m.latitude,
            'longitude': m.longitude,
        }
        for m in mechanics
    ]
    return JsonResponse({'results': data})
