def validate_symbol(symbol: str) -> str:
    """
    Validate and normalize trading symbol.
    """
    if not symbol:
        raise ValueError("Trading symbol cannot be empty.")

    return symbol.upper()


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.
    """
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return quantity