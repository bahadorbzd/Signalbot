from dataclasses import dataclass

@dataclass
class CandleDTO:
    symbol: str
    timestamp: int
    open_price: float
    close_price: float
    high_price: float
    low_price: float
    volume: float
    amount: float