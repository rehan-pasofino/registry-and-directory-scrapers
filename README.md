# Registry & Directory Scrapers

Small single-purpose scrapers for public registries and directories: Gas Safe Register (UK), NC Secretary of State, Elite Prospects, RedWeek, NAFED, Medix, a product catalog site, and a few GPT text-processing experiments.

## Tech stack

beautifulsoup4, pandas, requests, selenium

## Layout

- `catalog-scraper/`
- `convention-site/`
- `elite-prospects/`
- `gas-safe-register/`
- `gpt-text-processing/`
- `medix/`
- `nafed/`
- `nc-secretary-of-state/`
- `population-data/`
- `redweek/`

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # add your own credentials
```

## Notes

Scraped data, spreadsheets, credentials and run output are intentionally not included. Client, site-account and spreadsheet identifiers were replaced with placeholders; supply your own through environment variables.
