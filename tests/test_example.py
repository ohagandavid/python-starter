def calculate_total(price: float, quantity: int) -> float:
    if price < 0 or quantity < 0:
        raise ValueError("Invalid values")

    return price * quantity


def test_calculate_total() -> None:
    assert calculate_total(10, 3) == 30


def test_negative_price() -> None:
    import pytest

    with pytest.raises(ValueError):
        calculate_total(-10, 3)
