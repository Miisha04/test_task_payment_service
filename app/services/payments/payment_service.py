from sqlalchemy.orm import Session

from app.schemas.payment import (
    PaymentCreateRequest,
    PaymentCreateResponse,
    TARIFFS
)

from app.services.payments.providers.registry import get_provider
from app.services.payments.tariff import get_tariff
from app.services.payments.providers.base import BasePaymentProvider

class PaymentService:

    @classmethod
    def create_payment(
        cls,
        session: Session,
        data: PaymentCreateRequest
    ) -> PaymentCreateResponse:
        
        tariff = get_tariff(data.tariff)
        provider: BasePaymentProvider = get_provider(data.provider)

        payment_url = provider.create_payment(
            amount=tariff.amount,
            description=tariff.description,
            user_id=data.user_id,
            method=data.method.value
        )

        return PaymentCreateResponse(payment_url=payment_url)