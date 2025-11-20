from fastapi import FastAPI

app = FastAPI(title="Fintech API", version="0.1.0")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/accounts/{account_id}/balance")
async def get_account_balance(account_id: str):
    # Placeholder: gerçekte service katmanından okunur
    return {"account_id": account_id, "balance": 10000, "currency": "TRY"}
