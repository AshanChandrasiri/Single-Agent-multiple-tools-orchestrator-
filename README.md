# Initial FastAPI Application

## Setup

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a PostgreSQL database that matches your `.env` values:

```sql
CREATE DATABASE agentic_clothing_store;
```

Update `.env` with your local PostgreSQL username and password.

For product embeddings, your PostgreSQL database also needs the `pgvector` extension available. The app runs this on startup:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

If your database user cannot create extensions, run that SQL once with a privileged user.

## Run

```powershell
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000` for the root endpoint or `http://127.0.0.1:8000/health` for a health check.

## Create A Product

```powershell
Invoke-RestMethod `
  -Uri http://127.0.0.1:8000/api/products `
  -Method Post `
  -ContentType "application/json" `
  -Body '{
    "name": "Classic Cotton Shirt",
    "description": "Soft everyday shirt",
    "category": "Shirts",
    "brand": "Luna",
    "base_price": 4500,
    "image_urls": [],
    "variants": [
      {
        "sku": "SHIRT-LUNA-WHITE-M",
        "color": "White",
        "size": "M",
        "price": 4500
      }
    ]
  }'
```
