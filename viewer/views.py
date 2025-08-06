from rest_framework import status, viewsets
from rest_framework.response import Response
from prediction_model.load_model import interpolate_missing_values, predict_unscaled_close_price
from signalbot import settings
from viewer.models import Candle
from django.utils import timezone
from datetime import timedelta
from rest_framework.decorators import action
from viewer.serializers import CandleSerializer
import pandas as pd


class CandleViewSet(viewsets.ModelViewSet):

    def get_queryset(self):
        return Candle.objects.all()

    @action(detail=False, methods=['get'], url_path='get_markets')
    def get_markets(self, request):
        return Response({
            "markets": settings.KUCOIN_MARKETS
        }, status=200)

    @action(detail=False, methods=['get'], url_path='get_candles')
    def get_candles(self, request):
        try:
            market = request.query_params.get('market')
            if not market:
                return Response({"error": "Missing 'market' query param."}, status=400)

            candles = Candle.objects.filter(
                market=market.upper(),
                time__gte=int((timezone.now() - timedelta(days=7)).timestamp()),
            ).order_by('-time')[:20]

            candles = list(candles)[::-1]

            serializer = CandleSerializer(candles, many=True)

            df = pd.DataFrame(serializer.data)
            df = interpolate_missing_values(df)


            exist = []
            last_time=None
            for candle in serializer.data:
                exist.append({
                    'price': float(candle['close_price']),
                    'timestamp': candle['time'],
                })
                last_time = candle['time']

            predictions = []
            for prediction in predict_unscaled_close_price(df).tolist():
                last_time += 300
                predictions.append({
                    'price': prediction,
                    'timestamp': last_time,
                })


            return Response({
                "exist": exist,
                "prediction": predictions,
            }, status=200)


        except Exception as e:
            return Response({"error": str(e)}, status=500)
