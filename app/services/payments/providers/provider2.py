from app.services.payments.external_gateway import make_new_payment

from app.services.payments.providers.base import BasePaymentProvider


class Provider2(BasePaymentProvider):

    provider_name = "provider2"

    def create_payment(
        self,
        amount: int,
        description: str,
        user_id: int,
        method: str,
    ) -> str:
        return make_new_payment(
            amount=amount,
            description=description,
            user_id=user_id,
            method=method,
            provider=self.provider_name,
        )