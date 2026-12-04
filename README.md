# AUREN Risk Agent Demo

External integration for the **AUREN Risk API** (`/risk` endpoint).

A Python CLI agent that calls the AUREN Risk API from outside the AUREN
project and renders a human-readable portfolio risk report with scored risk
drivers and forward-looking stress-test dates.

## Live API endpoint

```
POST https://auren-api-8yrq.onrender.com/risk
Content-Type: application/json

{"weights": {"NVDA": 35, "AAPL": 30, "MSFT": 20, "BTC-USD": 15}}
```

## Usage

```bash
python auren_risk_agent.py
```

Custom portfolio:

```bash
python auren_risk_agent.py --portfolio '{"NVDA": 35, "AAPL": 30, "MSFT": 20, "BTC-USD": 15}'
```

Raw JSON output, written to a file:

```bash
python auren_risk_agent.py --json --output risk.json
```

## Sample output

```
============================================================
AUREN RISK ANALYSIS REPORT
============================================================
Generated: 2026-12-04 08:12:50
API Endpoint: https://auren-api-8yrq.onrender.com/risk

PORTFOLIO COMPOSITION:
----------------------------------------
  NVDA           35.0%
  AAPL           30.0%
  MSFT           20.0%
  BTC-USD        15.0%
  TOTAL         100.0%

NORMALIZED WEIGHTS (from API):
----------------------------------------
  NVDA         0.3500
  AAPL         0.3000
  MSFT         0.2000
  BTC-USD      0.1500

RISK SCORE:
----------------------------------------
  Score: 50/100
  Level: Medium

RISK DRIVERS:
----------------------------------------
  - Largest holding is 35% (over 30%)
  - Behaves like only 3.6 assets
  - 85% sits in one sector

DETAILED HITS:
----------------------------------------
  [20 pts] Largest holding is 35% (over 30%)
  [15 pts] Behaves like only 3.6 assets
  [15 pts] 85% sits in one sector

STRESS TEST DATES:
----------------------------------------
  731 forward-looking stress dates
  First: 2024-12-04
  Last:  2026-12-04
============================================================
```

## Dependencies

```
requests
```

## Integration notes

- The API rejects a bare weights mapping (`422 missing body.weights`); weights
  must be nested under a `weights` key.
- Weights are sent as percentages and normalized server-side.
- The response carries `score`, `level`, `normalized_weights`, `reasons`,
  `hits` (point value + reason), and `dates` (stress-test horizon).

## Author

Built by [gramssz](https://github.com/gramssz) as a submission to the AUREN
API Integration bounty ($25 USDC).
