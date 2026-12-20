<div align="center">

<p><a href="https://zaimzamzuri.my/venturi/"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/hero-dark.svg"><img src=".github/readme/hero-light.svg" width="830" alt="Venturi. Sales funnels and checkout you own. Narrow the path. Speed up the sale. Free and open source, AGPL-3.0, plain PHP and MySQL. A gauge reads 0.57 ms, the median time a published page takes to answer. Below, a venturi tube: visitors flow in wide on the left in blue, speed up through the narrow checkout, and leave on the right in coral, paid."></picture></a></p>

**Venturi is a sales funnel and checkout that runs on your own server. Free, open source, no fee per funnel.**<br>Sales page, order form, one-click upsells and thank-you page, paid the way your buyers already pay.

**[Website](https://zaimzamzuri.my/venturi/)** · **[Try the demo](https://zaimzamzuri.my/venturi/demo/)** · [Set up](#set-up-in-minutes) · [Every feature](#every-feature) · [Payment methods](#payment-methods) · [Install](#install) · [License: AGPL-3.0](LICENSE)

[![Tests](https://github.com/zaimzamzuri/venturi/actions/workflows/tests.yml/badge.svg)](https://github.com/zaimzamzuri/venturi/actions/workflows/tests.yml) [![Latest release](https://img.shields.io/github/v/release/zaimzamzuri/venturi?label=latest&color=c23a1c)](https://github.com/zaimzamzuri/venturi/releases/latest)

</div>

```sh
git clone https://github.com/zaimzamzuri/venturi.git
```

<sub>Or download <a href="https://github.com/zaimzamzuri/venturi/releases/latest/download/venturi.zip">venturi.zip</a>. Then point your web root at <code>public/</code> and open the site in a browser: the installer does the rest. Details under <a href="#install">Install</a>, with steps for <a href="#on-cpanel-hosting">cPanel hosting</a>.</sub>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="https://zaimzamzuri.my/venturi/img/flow-dark.webp"><img src="https://zaimzamzuri.my/venturi/img/flow-light.webp" alt="Studio's flow map for a funnel: the sales page, the order form, an upsell and a downsell side by side, with a stream behind them as wide as the visitors who reach each page, and each page's visitors and sales."></picture>

<p align="center"><sub>Studio's flow map: every page of a funnel, with a stream as wide as the visitors who reach it, so you see where people drop off.</sub></p>

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/band-01-dark.svg"><img src=".github/readme/band-01-light.svg" width="830" alt="Section 1 of 7: Why Venturi"></picture>

## Why Venturi

For people who sell with ads: online sellers, marketers running Facebook, TikTok and Google ads, and agencies that run shops for their clients.

- **Your ad money lands on a page that's already built.** When you publish, Venturi writes each page as a ready file. A visit reads that file: no database, no session, nothing to wait for. Pages stay fast when an ad sends a crowd.
- **Every lead and sale reaches your ads, past ad blockers too.** Switch on Meta or TikTok and each lead and sale is also sent from your server, with the same event id as the browser's, so iPhones and ad blockers don't hide it and it counts once. Google Analytics and Google Ads get them from the page, each order counted once.
- **Win back the buyers who didn't pay.** Someone who filled in the order form but stopped at the payment page gets a friendly email with a button to their saved order, ready to pay, and a discount code if you want one: the link applies it. Buyers who left only a phone number wait in a list with a WhatsApp button, the message typed in.
- **Fewer parcels that come back.** Cash-on-delivery buyers confirm or cancel their order from a link before you ship. Numbers with parcels sent back before show a warning, and numbers you block, or with too many refusals, are asked to pay another way.
- **See which ads pay.** Import what each campaign spent, or have Meta and TikTok send it every night, and e

[...截断...]

ach campaign shows the sales its ads brought, its ROAS and cost per order, and Paying or Losing against your break-even ROAS. Orders find their campaign by its ID, so renaming a campaign doesn't break the numbers.
- **Ship without copying addresses.** Switch on Couriers and book EasyParcel or Delyva from the order, at your own account's prices, or tick many orders at once. The order is marked sent with its tracking number, the buyer follows the parcel on a page in your look, and cash on delivery is marked paid when it's delivered.
- **Tax and invoices done for you.** Charge SST, VAT or GST, and give every paid order a numbered invoice the buyer opens as a page or a PDF. In Malaysia, send e-invoices to LHDN MyInvois, the monthly consolidated one included.
- **More from every buyer.** An order bump on the order form, one-click upsells and downsells after it, and discount codes. With Stripe, CHIP, Paystack and Flutterwave, a buyer who paid by card says yes to an upsell without typing the card again.
- **Get paid every month, not once.** Sell memberships, coaching, courses paid monthly, payment plans and subscription boxes, with free days or an intro price if you like. A card saved with Stripe, CHIP, Paystack or Flutterwave is charged on the day; FPX, e-wallets and bank transfers get an email with a link to pay. Late payments are chased for you, and each buyer has a page to pay, cancel or change their mind.
- **Members-only pages, no password to forget.** Lock any page to the buyers of the products you choose, and release a course week by week. Buyers sign in with a link sent to their email.
- **Sell the way your buyers pay.** Stripe, PayPal, CHIP, Bayarcash, Billplz, ToyyibPay, senangPay, Mollie, Razorpay, Xendit, Paystack, Flutterwave, Mercado Pago and Square are built in, plus cash on delivery and bank transfer. Missing one? Add it as a zip that an AI can write from the built-in guide.
- **Let others sell for you.** Switch on Affiliates and each affiliate gets their own link and a private page with their clicks, sales and money. A commission waits until the order is paid and your return time is over, so refunds and returned parcels earn nothing.
- **Know when a split test is really won.** Each version shows how sure you can be that it beats the original, and Studio says in one sentence when to pick a winner, when to wait, and about how many more visitors it takes.
- **Nothing to pay per funnel, contact or store.** Venturi is free software. Run several stores from one install, each on its own domain or under a folder of your site.
- **Every word, block and colour is yours.** Reword any text a buyer reads, per store. Pages in 7 languages. Your own HTML, CSS and tracking code for a store or for one page, and your own CSS classes on any block.
- **No surprises with money.** A payment counts only when the payment service confirms exactly the amount and currency of that order, and a sale counts once, however many times the service confirms it.
- **Your data stays with you.** Pages, orders and contacts are files and rows on your server. Venturi doesn't call home: it only talks to the payment services and modules you switch on.
- **Backups that leave the server.** Back up the shop daily, sealed with a passphrase only you know, to Amazon S3, Cloudflare R2, Backblaze B2 or your own SFTP server. Restoring asks twice and can be undone, and a sealed copy moves the shop to a new server with its payment keys still working.

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/band-02-dark.svg"><img src=".github/readme/band-02-light.svg" width="830" alt="Section 2 of 7: Fast and light"></picture>

## Fast, and light on your server

A published page is a file Venturi wrote once, when you pressed Publish. Every visitor after that gets the file.

<p><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/numbers-dark.svg"><img src=".github/readme/numbers-light.svg" width="830" alt="Measured on a 