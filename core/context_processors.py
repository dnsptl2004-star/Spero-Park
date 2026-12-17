"""Context processors for global template variables."""
from .models import SiteSetting


def site_settings(request):
    """Provide global park settings to all templates."""
    return {'site_settings': SiteSetting.get_solo()}
