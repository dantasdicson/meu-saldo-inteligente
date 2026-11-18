from .market_data import get_market_summary
from .models import UserProfile


def site_header(request):
    profile = None
    market_data = {
        'configured': False,
        'items': [],
        'missing': [],
        'error': '',
    }
    if request.user.is_authenticated:
        try:
            profile = request.user.financial_profile
        except UserProfile.DoesNotExist:
            pass
        market_data = get_market_summary()

    return {
        'header_profile': profile,
        'header_market_data': market_data,
    }
