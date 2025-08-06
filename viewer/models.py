from django.db import models

class Candle(models.Model):
    id = models.AutoField(primary_key=True)
    time = models.BigIntegerField(db_index=True)
    market = models.CharField(max_length=10,db_index=True)
    open_price = models.DecimalField(max_digits=20, decimal_places=8)
    close_price = models.DecimalField(max_digits=20, decimal_places=8)
    high_price = models.DecimalField(max_digits=20, decimal_places=8)
    low_price = models.DecimalField(max_digits=20, decimal_places=8)
    volume = models.DecimalField(max_digits=20, decimal_places=8)
    amount = models.DecimalField(max_digits=30, decimal_places=8)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['market', 'time'], name='unique_market_time')
        ]