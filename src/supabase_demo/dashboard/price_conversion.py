
def cents_to_dollars(price_cents: int) -> float:
    """Convert a price from cents to dollars."""
    return price_cents / 100

def dollars_to_cents(price_dollars: float) -> int:
    """Convert a price from dollars to cents."""
    return round(price_dollars * 100)