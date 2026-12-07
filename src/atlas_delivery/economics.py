"""Per-delivery unit economics. Inputs are ASSUMPTIONS until sourced."""

from dataclasses import dataclass, fields


@dataclass(frozen=True)
class Assumptions:
    aircraft_cost_usd: float
    aircraft_life_deliveries: int
    energy_cost_per_delivery_usd: float
    maintenance_cost_per_delivery_usd: float
    insurance_cost_per_delivery_usd: float
    operator_cost_per_hour_usd: float
    aircraft_per_operator: int
    deliveries_per_aircraft_hour: float

    def __post_init__(self) -> None:
        for f in fields(self):
            if getattr(self, f.name) <= 0:
                raise ValueError(f"{f.name} must be positive")


def cost_per_delivery(a: Assumptions) -> float:
    """Variable plus amortized cost of one delivery, excluding overhead and fees."""
    hardware = a.aircraft_cost_usd / a.aircraft_life_deliveries
    labor = a.operator_cost_per_hour_usd / (
        a.aircraft_per_operator * a.deliveries_per_aircraft_hour
    )
    return (
        hardware
        + labor
        + a.energy_cost_per_delivery_usd
        + a.maintenance_cost_per_delivery_usd
        + a.insurance_cost_per_delivery_usd
    )


def margin_per_delivery(revenue_per_delivery_usd: float, a: Assumptions) -> float:
    """Revenue minus cost_per_delivery. Negative means the model loses money per order."""
    return revenue_per_delivery_usd - cost_per_delivery(a)
