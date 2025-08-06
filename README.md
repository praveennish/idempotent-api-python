## 🔧 Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate   # or venv\\Scripts\\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload

# TEST curl multiple times, 1st message should display paid and rest calls displays replayed
curl -X POST http://127.0.0.1:8000/payments \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: abc123" \
  -d '{"amount": 100, "to_account": "alice@example.com"}'

