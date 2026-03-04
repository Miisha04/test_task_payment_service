from abc import ABC, abstractmethod

class BasePaymentProvider(ABC):

    @abstractmethod
    def create_payment(
        self,
        amount: int,
        description: str,
        user_id: int,
        method: str
    ) -> str:
        pass