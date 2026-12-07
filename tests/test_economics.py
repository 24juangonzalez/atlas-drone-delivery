import pytest

from atlas_delivery.economics import Assumptions, cost_per_delivery, margin_per_delivery


def make(**over: float) -> Assumptions:
    base = {
        "aircraft_cost_usd": 10_000,
        "aircraft_life_deliveries": 5_000,
        "energy_cost_per_delivery_usd": 0.1,
        "maintenance_cost_per_delivery_usd": 0.5,
        "insurance_cost_per_delivery_usd": 0.2,
        "operator_cost_per_hour_usd": 30,
        "aircraft_per_operator": 5,
        "deliveries_per_aircraft_hour": 2,
    }
    base.update(over)
    return Assumptions(**base)


def test_known_answer() -> None:
    # 2.0 hardware + 3.0 labor + 0.1 + 0.5 + 0.2
    assert cost_per_delivery(make()) == pytest.approx(5.8)


def test_margin_can_be_negative() -> None:
    assert margin_per_delivery(4.0, make()) == pytest.approx(-1.8)


def test_rejects_non_positive_inputs() -> None:
    with pytest.raises(ValueError):
        make(aircraft_per_operator=0)
