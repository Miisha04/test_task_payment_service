from app.schemas.payment import TariffPlan, TARIFFS, TariffConfig


def get_tariff(plan: TariffPlan) -> TariffConfig:
    try:
        return TARIFFS[plan]
    except KeyError:
        raise ValueError("Tariff not found")