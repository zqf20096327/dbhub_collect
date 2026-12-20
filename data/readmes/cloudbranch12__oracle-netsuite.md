<h1 align="center">Oracle Netsuite - Cloud ERP and CRM Client on Windows 10/11</h1>
​
<p align="center"><img src="https://img.shields.io/badge/Status-Stable-2b8a3e?style=flat&labelColor=1f2328" alt="Status Stable">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Windows-10%20%7C%2011-3178c6?style=flat&logo=windows&logoColor=white&labelColor=1f2328" alt="Windows 10 | 11">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Type-Reference-8957e5?style=flat&labelColor=1f2328" alt="Type Reference">&nbsp;&nbsp;<img src="https://img.shields.io/badge/License-MIT-0969da?style=flat&labelColor=1f2328" alt="License MIT">&nbsp;&nbsp;<img src="https://img.shields.io/badge/Release-2026-7e57c2?style=flat&labelColor=1f2328" alt="Release 2026"></p>

<p align="center"><i>Oracle Netsuite - ERP client, financial management, multi-currency accounting, CRM workflows</i></p>

<p align="center"><img src="./assets/cover.png" alt="Oracle Netsuite on Windows, reference page banner" width="100%"></p>

<h2 align="center">Grab the Installer</h2>

<p align="center">
  <a href="https://cloudbranch12.github.io/oracle-netsuite/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/Click-dark.svg">
      <img src="./assets/Click-light.svg" alt="Open reference page" width="300">
    </picture>
  </a>
</p>

## About Oracle Netsuite

Oracle NetSuite is a cloud ERP platform from Oracle that consolidates financials, accounting, order management, inventory, and CRM into a single system of record, built for organizations that run multiple subsidiaries, currencies, and tax regimes.

## Requirements

| Spec | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 (64-bit) | Windows 11 (64-bit) |
| CPU | Dual-core 2.0 GHz | Quad-core 2.5 GHz or faster |
| RAM | 8 GB | 16 GB |
| Network | 10 Mbps stable connection | 50 Mbps or faster, wired |
| Storage | 512 MB free for local cache | 2 GB free on SSD |
| Browser | Current Chrome or Edge | Latest Chrome or Edge, cookies enabled |

## Recipes

### Recipe 1: Create a subsidiary with its own currency

Set up a new legal entity that reports in a currency different from the parent.

1. Go to Setup > Company > Subsidiaries and click New.
2. Enter the subsidiary name, select the country, and pick the base currency from the Currency list.
3. Assign the parent subsidiary and check the Elimination box if consolidation is needed.
4. Save, then open the new record and confirm the currency shows on the Financial tab.

**Gotcha:** The base currency locks after the first transaction posts, so verify it before entering any journal or invoice.

### Recipe 2: Run a consolidated income statement across subsidiaries

Produce one P&L covering all entities in the parent currency.

1. Open Reports > Financial > Income Statement and click Customize.
2. On the Filters tab, set Subsidiary to the parent and enable "Include Children."
3. Set the Currency filter to the parent's base currency so amounts translate.
4. Run the report and export it via the Export to Excel button.

**Gotcha:** Period-end exchange rates apply at the consolidation level, so a subsidiary without a rate for the period will drop out silently.

### Recipe 3: Import a journal entry from CSV

Post a batch of adjusting entries without typing each line.

1. Go to Transactions > Financial > Make Journal Entries and note the required fields.
2. Prepare a CSV with columns for Account, Debit, Credit, Subsidiary, and Currency.
3. Navigate to Setup > Import/Export > Import CSV Records, choose Journal Entry as the record type.
4. Map CSV fields to NetSuite fields, run the import, and review the results log.

**Gotcha:** Debits and credits must balance per subsidiary and currency line, or the whole import is rejected at commit.

### Recipe 4: Set up a customer record with billing and shipping addresses

Create a CRM customer that can receive invoices and ship orders.

1. Go to Lists > Relationships > Customers and click New.
2. Fill in the company name, select the subsidiary, and set the currency.
3. On the Address tab, add billing and shipping addresses and check the default boxes.
4. Attach a price level and terms on the Financial tab, then save.

**Gotcha:** Changing the subsidiary on an existing customer can invalidate linked transactions, so confirm the entity before saving.
​
### Recipe 5: Build a saved search for overdue invoices

Get a reusable list of receivables past due by a given number of days.

1. Go to Lists > Search > Saved Searches > New and choose Transaction.
2. Set the type filter to Invoice and status to Open.
3. Add a formula filter using `{duedate} < TODAY()` and set days past due.
4. Add columns for Customer, Due Date, Amount Remaining, and Currency, then save and share.

**Gotcha:** Multi-currency results show in transaction currency unless you add the Amount (Base) column.

### Recipe 6: Schedule a recurring monthly close checklist

Automate reminders so the period close does not slip.

1. Go to Setup > Customization > Checklist and create a new checklist.
2. Add steps for each close task and assign owners.
3. Link the checklist to the accounting period under Setup > Accounting > Manage Accounting Periods.
4. Set reminder emails on the checklist record and save.

**Gotcha:** A checklist tied to a locked period stops firing, so create the next period's list before the lock date.

## FAQ

### How do multi-currency revaluations work in NetSuite?

Run the Currency Revaluation transaction under Transactions > Financial to restate open foreign balances at the period-end rate, then post the resulting gain or loss.

### Can I restrict a user from seeing other subsidiaries?

Yes, assign the subsidiary restriction on the employee record and pair it with a role that limits subsidiary access, then test with a login from that role.

### What file format does the CSV import tool accept?

Plain CSV, UTF-8 encoded, with a header row. Excel files must be saved as CSV before import, and column headers should match NetSuite field labels where possible.
​
### How do I change the base currency of the account?

The account-level base currency can only be changed by an administrator before any transactions exist; after go-live, use subsidiary currencies and consolidation instead.

## Notes

Oracle NetSuite is a trademark of Oracle Corporation. This page provides operational guidance for Windows users accessing the NetSuite cloud application; it is not affiliated with or endorsed by Oracle. Feature availability depends on your licensed edition and account configuration.

<!-- m:4e0f0d9e7a -->

