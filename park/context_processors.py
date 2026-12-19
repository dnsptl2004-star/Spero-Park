from .models import ParkInfo


def park_info(request):
    """Make park_info available in every template."""
    return {'park_info': ParkInfo.get_solo()}
