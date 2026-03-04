from app.schemas.payment import PaymentProvider
from app.services.payments.providers.provider1 import Provider1
from app.services.payments.providers.provider2 import Provider2

PROVIDERS = {
    PaymentProvider.PROVIDER1: Provider1(),
    PaymentProvider.PROVIDER2: Provider2(),
}

def get_provider(provider: PaymentProvider):
    return PROVIDERS[provider]