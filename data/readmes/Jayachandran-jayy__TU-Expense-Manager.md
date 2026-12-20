# TU Expense Tracker

<p align="center">
  <img src="assets/icon/app_icon.png" alt="TU Expense Tracker Logo" width="96" height="96" />
</p>

<p align="center">
  <strong>Smart, 100% private, and automated personal expense tracking for Android.</strong><br>
  Turns bank SMS alerts into a categorized ledger instantly — no account logins, no cloud requirement, and zero ads.
</p>

<p align="center">
  <a href="https://f-droid.org/packages/com.tu.expense.manager/">
    <img src="https://fdroid.gitlab.io/artwork/badge/get-it-on.png" alt="Get it on F-Droid" height="60" />
  </a>
</p>

<p align="center">
  <a href="https://github.com/sponsors/Jayachandran-jayy">
    <img src="https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="Sponsor on GitHub" />
  </a>
</p>

<p align="center">
  <a href="#-overview-what-is-tu-expense-tracker">Overview</a> •
  <a href="#-key-features">Key Features</a> •
  <a href="#-visual-tour">Visual Tour</a> •
  <a href="#-how-to-install-simple-step-by-step-guide">Install Guide</a> •
  <a href="#-technical-architecture--developer-guide">Technical Guide</a> •
  <a href="#self-hosting-optional">Self-Hosting</a> •
  <a href="#-support-the-project">Support</a>
</p>

---

## ✨ Overview: What is TU Expense Tracker?

**TU Expense Tracker** is a modern personal finance app designed for simplicity, privacy, and speed.

Instead of manually typing every daily expense or giving third-party apps access to your bank accounts, TU Expense Tracker **automatically reads your incoming bank transaction SMS alerts** (YES Bank, HDFC, ICICI, SBI, Axis, Kotak, UPI, credit cards, and debit cards) directly on your device.

- 🔒 **100% Private & Offline First**: Everything stays strictly on your phone in a local SQLite database. No data ever leaves your device unless you choose to sync with your own self-hosted server, or switch on anonymous SMS sample sharing (off by default).
- ⚡ **Zero Manual Effort for Routine Purchases**: Categorize a store once (e.g., *Swiggy → Food*), and the app remembers it forever.
- ✂️ **Smart Multi-Category Splitting**: Easily split multi-item receipts (e.g., *Amazon* or *Supermarkets*) across several categories.
- 🎨 **Beautiful Modern UI**: Built with Flutter featuring smooth rounded fintech cards, vibrant category emojis, customizable accent palettes, and a true battery-saving OLED pitch black mode.

---

## 🌟 Key Features

### 1. 🏷️ Smart Merchant Defaults & Memory
Categorizing a merchant once applies to every past and future transaction from that merchant.
- **Set Once, Categorize Forever**: When you assign a category (e.g., *Zepto → Grocery*), check *"Also make this the default for Zepto"* to auto-categorize all future alerts.
- **"Always Ask Me" Mode**: For multi-purpose merchants like Amazon or department stores, set them to *"Always ask me"*. The app leaves them for you to review and split without guessing incorrectly.
- **Retroactive Backfill**: Setting a default asks if you'd like to update all past transactions from that merchant in one tap.

### 2. ✂️ Multi-Category Transaction Splitting
Real-world spending rarely fits into a single bucket. When a single ₹3,450 payment covers groceries, home supplies, and snacks:
- **Instant Split Editor**: Split any transaction into multiple custom categories and amounts.
- **Auto-Balanced Remainder**: The last row automatically calculates the remaining balance as you type across both the split editor and manual/email transaction entry screens, ensuring your figures always add up down to the paisa.
- **Accurate Charting**: Filtered views and monthly reports count only the exact split lines corresponding to each category.

### 3. ⚡ Automated Bank SMS Ingestion & Manual Cash Entry
- **Automatic Intake**: Reads transactional SMS from major Indian banks and UPI gateways in real time without waking up unnecessary background services. Supported formats include Indian Bank, HDFC (multiline, card, ATM c

[...截断...]

ash withdrawals, BillPay, debit mandates, NetBanking online transfers, & Cash Deposit Machine alerts), RBL Bank (credit card), YES Bank, SBI, ICICI, Axis Bank (single-line & multi-line UPI), Kotak Mahindra, Canara Bank, Bank of Baroda, IDFC FIRST Bank, Federal Bank, Punjab National Bank (PNB), Union Bank of India, and RuPay card UPI.
- **Inverted Date & Extended Ref Support**: Intelligently parses SMS structures where transaction dates precede merchants (e.g. `Sent Rs.90.00 from A/c *4668 on 12-10-26 to M/S.RAJALAKSHMI EDUCATION SERV...`) and captures `RRN`, `UTR`, or `Ref no` reference codes.
- **Track Received Amounts Toggle (Off by Default)**: Control whether incoming credits and refunds appear in your transaction stream and monthly summaries. When disabled, your ledger focuses exclusively on actual spending; enable it anytime in Settings to track received income with green `+₹` badges and net cash flow stats.
- **Full Transaction Editing**: Need to fix an amount, change a date/time, correct a merchant, or adjust a category? Tap any transaction and select **Edit transaction** to modify its price, date, time, merchant, category/splits, payment method, direction, or note on mobile or via the web dashboard.
- **Manual Cash Tracking**: Need to record cash payments or transactions from unlinked accounts? Tap **+ Add Transaction** to log entries manually in seconds.
- **Safe & Idempotent**: Multi-layer deduplication prevents double-counting, even if bank alerts are received multiple times or rescanned. Whenever an auto-added transaction's amount or date is edited, the system safely tombstones its old natural key in the background so future SMS inbox rescans never re-import the unedited alert.
- **Accurate Clock Time Extraction**: Accurately extracts explicit transaction clock times from diverse SMS timestamp formats (including ISO, commas, dots, `at`, and month-first names). When SMS bodies contain only a calendar date, the parser borrows the message arrival time (or defaults to midnight for manual paste) rather than zeroing timestamps.

### 4. 🧠 On-Device AI SMS Parser & Fallback (Optional & 100% Offline)
For unformatted or non-standard SMS messages where deterministic regex patterns fail, TU Expense Tracker includes an optional, privacy-respecting on-device AI assistant powered by `llama.cpp` and Qwen 2.5 (0.5B Instruct):
- **100% Offline & Private**: Runs directly on your device CPU. No API keys, no internet connection required for parsing, and zero financial telemetry leaves your phone. The only optional upload is the anonymous SMS sample you choose to send (see 4.1).
- **Zero APK Bloat (F-Droid Compliant)**: Model weights are never bundled into the APK to keep the app lightweight (~25 MB). Download the model (~469 MB) on-demand in Settings or import any custom GGUF model from device storage.
- **On-Device RAG Prompt Augmentation (`LocalRagRetriever`)**: Automatically enriches the LLM prompt with matching bank exemplars from a code-baked knowledge bank (`rag_exemplars.dart`) and known user merchants/accounts, boosting accuracy while remaining 100% offline with zero network latency.
- **Background Fallback**: When enabled in Settings, the AI automatically steps in when regular regex parsing fails during SMS scans.
- **Scan Existing SMS for Review (`ScanReviewScreen`)**: Run a full inbox and unadded SMS scan on demand using both regex and on-device AI. Found transactions are presented in an interactive review checklist where you can toggle candidates, inspect raw SMS bodies, see cumulative totals, and batch-add them with one tap.
- **Unified Paste Transaction Dialog (`PasteTransactionDialog`)**: Directly paste any bank SMS or email notification text from your clipboard. The system cascades through SMS patterns, email templates, and on-device AI to extract details and opens `AddTransactionScreen` pre-filled for rapid confirmation.
- **✨ AI Quick Actions**: Accessible via the Transaction Actions bottom sheet (`Icons.grid_view_rou