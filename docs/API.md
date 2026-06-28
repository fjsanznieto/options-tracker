# API Documentation

## Overview

Options Tracker proporciona una API REST para buscar y analizar opciones del mercado USA.

## Base URL

```
http://localhost:5000/api
```

## Endpoints

### 1. Health Check

**Endpoint:** `GET /api/health`

**Response:**
```json
{
  "status": "ok"
}
```

---

### 2. Search Options

**Endpoint:** `GET /api/options/search`

**Query Parameters:**
- `symbol` (required): Stock ticker symbol (e.g., AAPL)
- `expiration` (optional): Expiration date in YYYY-MM-DD format

**Example:**
```
GET /api/options/search?symbol=AAPL&expiration=2026-07-17
```

**Response:**
```json
{
  "symbol": "AAPL",
  "options": [
    {
      "symbol": "AAPL",
      "strike": 150.0,
      "type": "call",
      "expiration": "2026-07-17",
      "bid": 2.45,
      "ask": 2.55,
      "volume": 1500,
      "openInterest": 50000
    }
  ]
}
```

---

### 3. Get Option Chain

**Endpoint:** `GET /api/options/chain`

**Query Parameters:**
- `symbol` (required): Stock ticker symbol

**Example:**
```
GET /api/options/chain?symbol=AAPL
```

**Response:**
```json
{
  "symbol": "AAPL",
  "underlyingPrice": 155.75,
  "chain": {
    "calls": [...],
    "puts": [...]
  }
}
```

---

### 4. Get Stock Quote

**Endpoint:** `GET /api/quote/<symbol>`

**Example:**
```
GET /api/quote/AAPL
```

**Response:**
```json
{
  "symbol": "AAPL",
  "price": 155.75,
  "bid": 155.72,
  "ask": 155.78,
  "volume": 50000000,
  "change": 2.45,
  "changePercent": 1.59
}
```

---

### 5. Search Call Options

**Endpoint:** `GET /api/options/calls`

**Query Parameters:**
- `symbol` (required): Stock ticker symbol
- `min_strike` (optional): Minimum strike price
- `max_strike` (optional): Maximum strike price

**Example:**
```
GET /api/options/calls?symbol=AAPL&min_strike=150&max_strike=160
```

**Response:**
```json
{
  "symbol": "AAPL",
  "calls": [
    {
      "strike": 150.0,
      "bid": 5.50,
      "ask": 5.60,
      ...
    }
  ]
}
```

---

### 6. Search Put Options

**Endpoint:** `GET /api/options/puts`

**Query Parameters:**
- `symbol` (required): Stock ticker symbol
- `min_strike` (optional): Minimum strike price
- `max_strike` (optional): Maximum strike price

**Example:**
```
GET /api/options/puts?symbol=AAPL&min_strike=150&max_strike=160
```

**Response:**
```json
{
  "symbol": "AAPL",
  "puts": [
    {
      "strike": 150.0,
      "bid": 1.20,
      "ask": 1.30,
      ...
    }
  ]
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "symbol parameter is required"
}
```

### 404 Not Found
```json
{
  "error": "Endpoint not found"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal server error"
}
```

---

## Rate Limits

Respeta los límites de tasa de tu plan de marketdata.app:
- Free tier: 100 requests/día
- Premium: Límites mayores según tu plan

---

## Examples with curl

### Search AAPL options
```bash
curl "http://localhost:5000/api/options/search?symbol=AAPL"
```

### Get AAPL quote
```bash
curl "http://localhost:5000/api/quote/AAPL"
```

### Search calls for TSLA between 200-220 strike
```bash
curl "http://localhost:5000/api/options/calls?symbol=TSLA&min_strike=200&max_strike=220"
```

---

## Python Example

```python
import requests

BASE_URL = "http://localhost:5000/api"

# Search options
response = requests.get(
    f"{BASE_URL}/options/search",
    params={"symbol": "AAPL"}
)
options = response.json()
print(options)

# Get quote
response = requests.get(f"{BASE_URL}/quote/AAPL")
quote = response.json()
print(f"AAPL Price: {quote['price']}")
```
