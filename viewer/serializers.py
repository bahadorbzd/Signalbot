from rest_framework import serializers
from viewer.models import Candle
from datetime import datetime, timezone


class CandleSerializer(serializers.ModelSerializer):
    time_iso = serializers.SerializerMethodField()

    class Meta:
        model = Candle
        fields = [
            'id',
            'market',
            'time',
            'time_iso',
            'open_price',
            'close_price',
            'high_price',
            'low_price',
            'volume',
            'amount',
        ]

    def get_time_iso(self, obj):
        return datetime.fromtimestamp(obj.time, tz=timezone.utc).isoformat()