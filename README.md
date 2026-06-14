# SQL Query Genie

Convert natural language into SQL queries using LangChain, Streamlit, and SQLite.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.45+-red)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-green)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Description

SQL Query Genie is a lightweight web app that allows users to query a SQLite e-commerce database in plain language.

Workflow:
1. User asks a question in English or Spanish.
2. The selected LLM generates SQL.
3. SQL runs against SQLite.
4. Results and technical explanation are shown.
5. If SQL fails, a self-healing loop attempts automatic correction.

## AI Provider Options

You can run the app with one of three providers:

| Provider | Default Model | Notes |
|---|---|---|
| Anthropic (Claude) | `claude-haiku-4-5` | Usually requires paid credits |
| Google Gemini | `gemini-2.5-flash` | Free tier available |
| OpenAI (GPT) | `gpt-4o-mini` | Usually requires paid credits |

If you do not have credits in OpenAI or Anthropic, use Gemini with `gemini-2.5-flash`.

## Data Model Reference

Use this model reference to know what you can ask.

### Tables and columns

| Table | Main columns |
|---|---|
| `customers` | `id`, `name`, `email`, `country`, `age`, `created_at` |
| `products` | `id`, `name`, `category`, `price`, `stock` |
| `orders` | `id`, `customer_id`, `status`, `total_amount`, `order_date` |
| `order_items` | `id`, `order_id`, `product_id`, `quantity`, `unit_price` |

### Relationships

- `customers.id -> orders.customer_id`
- `orders.id -> order_items.order_id`
- `products.id -> order_items.product_id`

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : appears_in
```

### Example questions

- Who are the top 10 customers by total spending?
- What is revenue by product category?
- Which products are out of stock?
- How many orders were placed in the last 30 days?
- What is average order value by country?

## Installation

### 1) Clone

```bash
git clone https://github.com/TU_USUARIO/sql-query-genie.git
cd sql-query-genie
```

### 2) Create and activate virtual environment

```bash
python3 -m venv sql
source sql/bin/activate
```

Windows:

```bash
sql\Scripts\activate.bat
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure API key in `.env`

Create the file:

```bash
cp .env.example .env
```

Then add one key (or more):

```env
# Anthropic (Claude)
ANTHROPIC_API_KEY=sk-ant-...your-key-here...

# Google Gemini (free tier available)
GOOGLE_API_KEY=AIza...your-key-here...

# OpenAI (GPT)
OPENAI_API_KEY=sk-...your-key-here...
```

You only need one valid key to run the app.

### 5) Initialize database

```bash
python src/db_manager.py --init
```

### 6) Run app

```bash
streamlit run app.py
```

App URL: http://localhost:8501

## Sidebar Usage

In the sidebar you can choose:
1. AI provider
2. Model

The app reconfigures automatically when selection changes.

## Project Structure

```text
sql-query-genie/
├── app.py
├── README.md
├── requirements.txt
├── .env.example
├── database/
│   ├── schema.sql
│   ├── seed_data.sql
│   └── ecommerce.db
├── prompts/
│   └── sql_prompt.txt
└── src/
    ├── db_manager.py
    ├── llm_chain.py
    └── self_healer.py
```

## License

MIT
