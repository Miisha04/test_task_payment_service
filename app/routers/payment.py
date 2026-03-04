from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session


from app.database import get_db
from app.schemas.payment import PaymentCreateRequest, PaymentCreateResponse
from app.services.payments.payment_service import PaymentService

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/create", response_model=PaymentCreateResponse)
async def create_payment(
    payment_data: PaymentCreateRequest,
    session: Session = Depends(get_db),
):
    try:
        return PaymentService.create_payment(
            session=session,
            data=payment_data,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )