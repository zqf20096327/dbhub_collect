# InvoicePilot — AI-Powered Invoice Processing System

```mermaid
flowchart TD
    A[Upload Invoice PDF] --> B[Extract PDF Text - PyMuPDF]
    B --> C[AI Extraction - Groq LLM]
    C --> D[Structured Invoice JSON]
    D --> E[Python Validation Engine]
    E --> F{Validation Checks}
    F -->|Duplicate / Unapproved Vendor| G[REJECTED]
    F -->|Missing PO / Mismatch| H[NEEDS_REVIEW]
    F -->|All Checks Pass| I[APPROVED]
    G --> J[TiDB Cloud Database]
    H --> J
    I --> J
    J --> K[Streamlit Dashboard]
```

Live Demo: https://invoicepilot.streamlit.app/
InvoicePilot is an AI-powered invoice processing application that automates invoice data extraction, validates invoice details against purchase orders (POs), and generates explainable processing decisions.

The application uses AI to extract structured information from PDF invoices and Python-based validation logic to determine whether an invoice should be approved, rejected, or sent for manual review.

## Key Features

- **PDF Invoice Upload:** Upload PDF invoices through an interactive Streamlit interface.
- **AI-Based Data Extraction:** Uses Groq LLM to extract invoice details and convert them into structured JSON.
- **Vendor Validation:** Checks whether the vendor exists and is approved.
- **Purchase Order Matching:** Retrieves corresponding purchase order details from CSV data.
- **Item-Level Validation:** Compares item names, quantities, and unit prices between invoices and purchase orders.
- **Duplicate Detection:** Prevents duplicate invoice processing using invoice number and vendor ID.
- **Explainable Decisions:** Provides a reason alongside each processing decision.
- **MySQL Integration:** Stores processed invoice records in a MySQL database.
- **Invoice Dashboard:** Displays invoice history and summary metrics.
- **Error Handling:** Handles empty PDFs, blank PDFs, corrupted PDFs, and extraction failures.
- **Unit Testing:** Includes automated validation tests using pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive user interface |
| Groq API | AI-based invoice data extraction |
| PyMuPDF | PDF text extraction |
| Pandas | Purchase order and vendor data handling |
| MySQL | Invoice record storage |
| pytest | Automated testing |

## Application Workflow

1. User uploads a PDF invoice.
2. PyMuPDF extracts text from the uploaded PDF.
3. Groq LLM extracts structured invoice information.
4. The application checks for duplicate invoices.
5. Vendor approval is validated.
6. The corresponding purchase order is retrieved.
7. Invoice items, quantities, and unit prices are compared against the purchase order.
8. Python decision logic generates the final processing status.
9. The invoice record is saved in MySQL.
10. The final decision and its explanation are displayed in Streamlit.

## Decision Outcomes

| Status | Description |
|---|---|
| APPROVED | Invoice items, quantities, and prices match the purchase order. |
| NEEDS_REVIEW | Missing purchase orders or mismatched invoice details require manual review. |
| REJECTED | Duplicate invoices, unapproved vendors, or database-saving failures result in rejection. |

Each decision includes an explanation to make the validation outcome understandable.

## Project Structure

```text
InvoicePilot/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── data/
│   ├── invoices/
│   ├── purchase_orders.csv
│   └── vendors.csv
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── decision_engine.py
│   ├── extraction.py
│   ├── llm_extraction.py
│   ├── po_matching.py
│   ├── schemas.py
│   └── validation.py
│
├── tests/
│   └── test_validation.py
│
└── outputs/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/HarshKaushik2203/InvoicePilot.git
cd InvoicePilot
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=invoicepilot
```

Never commit your actual API key or database credentials to GitHub.

### 5. Configure MySQL

Create the database:

```sql
CREATE DATABASE invoicepilot;
```

Create the invoice history table:

```sql
USE invoicepilot;

CREATE TABLE processed_invoices (
    id INT PRIMARY KEY AUTO_INCREMENT,
    invoice_number VARCHAR(50) NOT NULL,
    vendor_id VARCHAR(20) NOT NULL,
    total_amount DECIMAL(12,2),
    status VARCHAR(20),
    UNIQUE(invoice_number, vendor_id)
);
```

Ensure MySQL is running and the database credentials in `.env` are correct.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Testing

Run the automated test suite:

```bash
pytest -v
```

The validation test suite currently contains 16 passing tests.

### Tested Scenarios

- Successful invoice validation.
- Invoice item price mismatch.
- Invoice quantity mismatch.
- Missing invoice items.
- Extra invoice items.
- Duplicate item handling.
- Vendor validation.
- Missing or unapproved vendors.
- Duplicate invoice detection.
- PDF extraction error handling.

## Sample Processing Scenario

**Purchase Order:** PO-1001

| Item | Quantity | Unit Price |
|---|---:|---:|
| Laptop | 10 | ₹50,000 |
| Mouse | 10 | ₹500 |

**Expected Invoice Total:** ₹5,05,000

If the invoice contains the same items, quantities, and prices, InvoicePilot generates:

**APPROVED**

If the mouse unit price is ₹600 instead of ₹500, the application generates:

**NEEDS_REVIEW**

Reason: Mouse unit price mismatch.

## Design Approach

InvoicePilot follows a hybrid AI and rule-based architecture.

- **AI handles extraction:** The LLM converts unstructured invoice text into structured data.
- **Python handles validation:** Deterministic business rules verify vendors, purchase orders, item names, quantities, and prices.
- **MySQL handles persistence:** Processed invoice records are stored for future reference.

This separation helps keep financial validation logic consistent and explainable rather than relying on an LLM to make financial approval decisions.

## Current Limitations

- Scanned PDFs without a readable text layer are not supported because OCR has not been implemented.
- The current interface processes one invoice PDF at a time.
- Purchase orders and vendor information are maintained using CSV files.
- The application generates invoice processing decisions; it does not execute payments.
- The current database stores invoice number, vendor ID, total amount, and processing status.

## Future Improvements

- OCR support for scanned invoices.
- Batch invoice processing.
- More robust invoice and purchase order matching.
- Improved input schema validation.
- Enhanced exception handling and monitoring.
- Deployment for production use.

## Author

**Harsh Kaushik**

B.Tech — Electronics and Communication Engineering  
National Institute of Technology, Kurukshetra

GitHub: [HarshKaushik2203](https://github.com/HarshKaushik2203)

---

*InvoicePilot — Making invoice processing smarter, faster, and more explainable.*
