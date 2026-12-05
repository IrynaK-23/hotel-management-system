import pytest
import hotel_core


def test_standard_price():
    hotel = hotel_core.Hotel()
    assert hotel.calculatePrice(
        101, "2026-11-09", "2026-11-10"
    ) == pytest.approx(1200)


def test_weekend_price():
    hotel = hotel_core.Hotel()
    assert hotel.calculatePrice(
        101, "2026-11-14", "2026-11-15"
    ) == pytest.approx(1440)


def test_seasonal_price():
    hotel = hotel_core.Hotel()
    assert hotel.calculatePrice(
        101, "2026-12-10", "2026-12-11"
    ) == pytest.approx(1560)


def test_combined_price():
    hotel = hotel_core.Hotel()
    assert hotel.calculatePrice(
        101, "2026-12-12", "2026-12-13"
    ) == pytest.approx(1872)


def test_multiple_nights():
    hotel = hotel_core.Hotel()
    assert hotel.calculatePrice(
        101, "2026-12-10", "2026-12-14"
    ) == pytest.approx(6864)


def test_extra_services():
    hotel = hotel_core.Hotel()
    assert hotel.calculateTotalPrice(
        101, "2026-12-10", "2026-12-14",
        True, True, True
    ) == pytest.approx(7864)
