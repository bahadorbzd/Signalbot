from viewer.views import CandleViewSet
from django.urls import path

urlpatterns = [
    path('markets/', CandleViewSet.as_view({'get': 'get_markets'}), name='get_markets'),
    path('candles/', CandleViewSet.as_view({'get': 'get_candles'}), name='get-candles'),
]