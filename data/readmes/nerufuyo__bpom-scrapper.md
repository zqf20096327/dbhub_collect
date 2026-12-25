<img src=".github/banner.jpg" alt="BPOM Scrapper, BPOM product registrations into PostgreSQL, as a sachet with the table columns for ingredients" width="100%">

# BPOM Scrapper

Food, medicine and cosmetics sold in Indonesia are registered with BPOM, the food and drug agency, and anyone can look one up on [cekbpom.pom.go.id](https://cekbpom.pom.go.id/all-produk). This script goes through that whole list, 100 records at a time, and puts it in your own PostgreSQL table.

## What one run does

1. Opens the search page like a visitor, for the cookies and a CSRF token
2. Asks how many records there are and starts a progress bar
3. Reads a page from the endpoint the site itself uses, drops what you already have, saves the rest
4. Waits half a second and takes the next page
5. If a request fails, waits longer each time and tries again. If the session expired (HTTP 419), it gets a new one
6. Stops at the end, or at the first page that keeps failing, and prints the totals

It always starts from page one. Stopping halfway is fine: the next run skips the records you have.

## What ends up in `bpom_products`

- **The product:** register number, name, brands, package, form, category, ingredients
- **Its papers:** status, submit, update and expiry dates, links for the public and for health workers
- **Who is behind it:** registrar, manufacturer and importer, with addresses
- **Halal certificate:** id and dates, when there is one

The rest of the columns are in `database.py`. Register number, name, category and status are indexed.

## Getting started

```sh
pip install -r requirements.txt
cp .env.example .env    # then put your own DATABASE_URL in it
python main.py
```

`DATABASE_URL` is the only setting you must fill in. The others have defaults: `BATCH_SIZE` 100, `REQUEST_TIMEOUT` 30 seconds, `MAX_RETRIES` 3, `SKIP_DUPLICATES` true. Set that last one to false and known records get their status and update date refreshed instead of skipped.
