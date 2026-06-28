# Usage Examples

## Installation

```bash
pip install -r requirements.txt
```

## Basic Usage

### Example 1: Search Options

```python
from src.tracker import OptionsTracker

# Create tracker instance
tracker = OptionsTracker()

# Search options for Apple
options = tracker.search_by_symbol('AAPL')

print(f"Found {len(options)} options contracts")
for opt in options[:5]:  # Print first 5
    print(f"  {opt['strike']} {opt['type'].upper()} - "
          f"Bid: ${opt.get('bid')}, Ask: ${opt.get('ask')}")
```

### Example 2: Get Option Chain

```python
# Get full option chain
chain = tracker.get_option_chain('MSFT')

print(f"MSFT Underlying Price: ${chain.get('underlyingPrice')}")
print(f"Calls available: {len(chain.get('calls', []))}")
print(f"Puts available: {len(chain.get('puts', []))}")
```

### Example 3: Get Stock Quote

```python
# Get current stock quote
quote = tracker.get_quote('GOOGL')

print(f"GOOGL: ${quote['price']}")
print(f"Bid: ${quote['bid']}, Ask: ${quote['ask']}")
print(f"Change: {quote['change']} ({quote['changePercent']}%)")
```

### Example 4: Search Call Options

```python
# Search call options with strike filter
calls = tracker.search_calls('TSLA', min_strike=200, max_strike=220)

print(f"Found {len(calls)} call options")
for call in calls[:10]:
    print(f"  ${call['strike']} - Bid: ${call.get('bid')}, Ask: ${call.get('ask')}")
```

### Example 5: Search Put Options

```python
# Search put options
puts = tracker.search_puts('SPY', min_strike=400, max_strike=420)

for put in puts[:5]:
    print(f"  ${put['strike']} - Volume: {put.get('volume')}")
```

## Using the API Server

### Start the Server

```bash
python -m src.api.server
```

The API will be available at `http://localhost:5000`

### Using Python Requests

```python
import requests

# Search options
response = requests.get('http://localhost:5000/api/options/search',
                       params={'symbol': 'AAPL'})
data = response.json()

print(f"Found {len(data['options'])} AAPL options")
```

### Using curl

```bash
# Search options
curl "http://localhost:5000/api/options/search?symbol=AAPL"

# Get stock quote
curl "http://localhost:5000/api/quote/MSFT"

# Search call options
curl "http://localhost:5000/api/options/calls?symbol=TSLA&min_strike=200&max_strike=220"
```

## Advanced Usage

### Filter by Utilities

```python
from src.tracker import OptionsTracker
from src.utils import (
    calculate_days_to_expiration,
    filter_by_strike_range,
    sort_by_volume
)

tracker = OptionsTracker()

# Get options
options = tracker.search_by_symbol('IBM')

# Filter by strike range
filtered = filter_by_strike_range(options, 120, 140)

# Sort by volume
sorted_options = sort_by_volume(filtered)

# Calculate days to expiration
for opt in sorted_options[:3]:
    days = calculate_days_to_expiration(opt['expiration'])
    print(f"${opt['strike']} - {days} days to expiration - Volume: {opt.get('volume')}")
```

### Data Analysis with Pandas

```python
import pandas as pd
from src.tracker import OptionsTracker

tracker = OptionsTracker()

# Get options and convert to DataFrame
options = tracker.search_by_symbol('AAPL')
df = pd.DataFrame(options)

# Filter and analyze
calls = df[df['type'] == 'call']
print(f"Average call price: ${calls['bid'].mean():.2f}")

# Group by expiration
by_exp = df.groupby('expiration').agg({
    'bid': 'mean',
    'volume': 'sum'
})
print(by_exp)
```

## Error Handling

```python
import logging
from src.tracker import OptionsTracker

logging.basicConfig(level=logging.INFO)

tracker = OptionsTracker()

try:
    options = tracker.search_by_symbol('INVALID_SYMBOL')
except Exception as e:
    logging.error(f"Error searching options: {e}")
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_tracker.py

# Run with verbose output
pytest -v
```
