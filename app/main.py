from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
import hashlib
from app.storage import store_result, get_result

app = FastAPI()

class Payment(BaseModel):
    amount: float
    to_account: str

@app.post("/payments")
async def process_payment(payment: Payment, idempotency_key: str = Header(None)):
    if not idempotency_key:
        return HTTPException(status_code=400, detail="Idempotency key is required")
    

    # Simulate a payment processing logic
    payment_id = hashlib.sha256(idempotency_key.encode()).hexdigest()
    
    stored = get_result(payment_id)

    if stored:
        return {"status": "replayed", "result": stored}
    
    response = {"message": f"paid {payment.amount} to {payment.to_account}"}
    store_result(payment_id, response)
    # Here you would typically save the payment to a database and check for duplicates using the idempotency key
    return response