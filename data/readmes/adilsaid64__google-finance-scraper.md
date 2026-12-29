# google-finance

A simple CLI for looking up quotes on Google Finance.

## Install

```bash
uv tool install git+https://github.com/adilsaid64/google-finance-scraper
```

Or with pipx:

```bash
pipx install git+https://github.com/adilsaid64/google-finance-scraper
```

## Usage

```bash
google-finance AAPL:NASDAQ SHOP:TSE EUR-USD BTC-USD
google-finance --json AAPL:NASDAQ
```

Use the symbol format from Google Finance URLs: `TICKER:EXCHANGE` for stocks and indices, or `BASE-QUOTE` for currencies and crypto.

## Python

```python
from google_finance import GoogleFinance, Quote, get_quote

quote: Quote = get_quote("AAPL:NASDAQ")
print(quote.price, quote.currency)

with GoogleFinance() as client:
    for symbol in ["AAPL:NASDAQ", "EUR-USD"]:
        print(client.get_quote(symbol).price)
```

## Development

```bash
uv sync
uv run google-finance AAPL:NASDAQ
uv run pytest
uv run ruff check
uv run mypy src tests
```

## Notes

Google Finance has no official API, so this tool can break when Google changes its pages. Check Google's terms before using it.

## License

GPL-3.0
