#!/usr/bin/env python3
"""
AUREN Risk API Demo Agent
External integration for AUREN Risk API (/risk endpoint).
Demonstrates portfolio risk analysis with formatted report output.
"""

import argparse
import json
import sys
import requests
from datetime import datetime
from typing import Dict, Any, List


API_URL = "https://auren-api-8yrq.onrender.com/risk"
DEFAULT_PORTFOLIO = {"NVDA": 35, "AAPL": 30, "MSFT": 20, "BTC-USD": 15}


def call_risk_api(weights: Dict[str, float]) -> Dict[str, Any]:
    """Call the AUREN Risk API with portfolio weights."""
    payload = {"weights": weights}
    response = requests.post(API_URL, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()


def format_risk_report(data: Dict[str, Any], portfolio: Dict[str, float]) -> str:
    """Format API response into a human-readable risk report."""
    lines = []
    lines.append("=" * 60)
    lines.append("AUREN RISK ANALYSIS REPORT")
    lines.append("=" * 60)
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"API Endpoint: {API_URL}")
    lines.append("")

    lines.append("PORTFOLIO COMPOSITION:")
    lines.append("-" * 40)
    total = sum(portfolio.values())
    for asset, pct in sorted(portfolio.items(), key=lambda x: -x[1]):
        lines.append(f"  {asset:<12} {pct:>6.1f}%")
    lines.append(f"  {'TOTAL':<12} {total:>6.1f}%")
    lines.append("")

    lines.append("NORMALIZED WEIGHTS (from API):")
    lines.append("-" * 40)
    for asset, weight in data.get("normalized_weights", {}).items():
        lines.append(f"  {asset:<12} {weight:.4f}")
    lines.append("")

    lines.append("RISK SCORE:")
    lines.append("-" * 40)
    score = data.get("score", 0)
    level = data.get("level", "Unknown")
    lines.append(f"  Score: {score}/100")
    lines.append(f"  Level: {level}")
    lines.append("")

    lines.append("RISK DRIVERS:")
    lines.append("-" * 40)
    for reason in data.get("reasons", []):
        lines.append(f"  • {reason}")
    lines.append("")

    lines.append("DETAILED HITS:")
    lines.append("-" * 40)
    for hit in data.get("hits", []):
        points, reason = hit
        lines.append(f"  [{points:>2} pts] {reason}")
    lines.append("")

    lines.append("STRESS TEST DATES:")
    lines.append("-" * 40)
    dates = data.get("dates", [])
    if dates:
        lines.append(f"  {len(dates)} forward-looking stress dates")
        lines.append(f"  First: {dates[0]}")
        lines.append(f"  Last:  {dates[-1]}")
    else:
        lines.append("  No stress test dates returned")
    lines.append("")

    lines.append("=" * 60)
    lines.append("End of Report")
    lines.append("=" * 60)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="AUREN Risk API Demo Agent")
    parser.add_argument("--portfolio", type=str, help="JSON portfolio weights")
    parser.add_argument("--output", type=str, help="Output file path")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    if args.portfolio:
        try:
            portfolio = json.loads(args.portfolio)
        except json.JSONDecodeError as e:
            print(f"Error parsing portfolio JSON: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        portfolio = DEFAULT_PORTFOLIO

    try:
        print("Calling AUREN Risk API...", file=sys.stderr)
        result = call_risk_api(portfolio)

        if args.json:
            output = json.dumps(result, indent=2)
        else:
            output = format_risk_report(result, portfolio)

        if args.output:
            with open(args.output, "w") as f:
                f.write(output)
            print(f"Report saved to {args.output}", file=sys.stderr)
        else:
            print(output)

    except requests.RequestException as e:
        print(f"API Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()