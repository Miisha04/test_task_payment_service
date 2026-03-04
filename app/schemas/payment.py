from enum import Enum
from pydantic import BaseModel, ConfigDict


class PaymentMethod(str, Enum):
    SBP = "sbp"
    CARD = "card"
    CRYPTO = "crypto"


class TariffPlan(str, Enum):
    ONE_MONTH = "1_month"
    SIX_MONTHS = "6_months"
    ONE_YEAR = "1_year"


class PaymentProvider(str, Enum):
    PROVIDER1 = "provider1"
    PROVIDER2 = "provider2"


class TariffConfig(BaseModel):
    amount: int
    description: str
    duration_days: int

TARIFFS = {
    TariffPlan.ONE_MONTH: TariffConfig(
        amount=199,
        description="Подписка на 1 месяц",
        duration_days=30
    ),
    TariffPlan.SIX_MONTHS: TariffConfig(
        amount=849,
        description="Подписка на 6 месяцев",
        duration_days=180
    ),
    TariffPlan.ONE_YEAR: TariffConfig(
        amount=1699,
        description="Подписка на 1 год",
        duration_days=365
    ),
}

class PaymentCreateRequest(BaseModel):
    user_id: int 
    tariff: TariffPlan
    method: PaymentMethod
    provider: PaymentProvider

    model_config = ConfigDict(from_attributes=True)


class PaymentCreateResponse(BaseModel):
    payment_url: str


