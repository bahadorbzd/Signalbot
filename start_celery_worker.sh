#!/bin/sh

echo "🚀 Calling initial fetch_market_candles task..."
python manage.py shell -c "from viewer.tasks import fetch_all_markets; fetch_all_markets.delay()"

echo "🎯 Starting Celery Worker..."
celery -A signalbot worker --pool=solo --loglevel=info