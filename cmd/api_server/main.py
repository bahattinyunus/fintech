from decimal import Decimal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from internal.core.accounts.service import get_account, transfer

app = FastAPI(title="Fintech API", version="0.1.0")


class TransferRequest(BaseModel):
    from_account_id: str = Field(..., description="Kaynak hesap ID")
    to_account_id: str = Field(..., description="Hedef hesap ID")
    amount: Decimal = Field(..., gt=0, description="Transfer tutarı")
    currency: str = Field(default="TRY", description="Para birimi")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/accounts/{account_id}/balance")
async def get_account_balance(account_id: str):
    account = get_account(account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")

    return {
        "account_id": account.id,
        "owner_name": account.owner_name,
        "balance": str(account.balance),
        "currency": account.currency,
    }


@app.post("/transactions/transfer")
async def create_transfer(req: TransferRequest):
    try:
        transfer(
            from_account_id=req.from_account_id,
            to_account_id=req.to_account_id,
            amount=req.amount,
            currency=req.currency,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return {"status": "ok"}
