# Customer Orders & Returns Dashboard (Streamlit)

## Overview
This project is a simple interactive dashboard built with **Streamlit** and **Plotly** to analyze:
- Customers
- Orders
- Returns

It includes filtering, KPIs, and interactive visualizations.

---

## Features
- 📊 Interactive Plotly charts
- 🎛 Sidebar filters:
  - Region
  - Category
  - Date range
- 📈 KPIs:
  - Total orders
  - Total sales
  - Total profit
  - Return rate
- 🔍 Data preview table

---

## Project Structure
```
.
├── streamlit_customer_orders_dashboard.py
├── customers.csv
├── orders.csv
├── returns.csv
├── requirements.txt
└── README.md
```

---

## Installation

1. Clone or download the project
2. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the App

Make sure your CSV files are in the same directory as the script.

```bash
streamlit run streamlit_customer_orders_dashboard.py
```

Then open the local URL (usually http://localhost:8501).

---

## Data Requirements

The app expects the following CSV files:
- `customers.csv`
- `orders.csv`
- `returns.csv`

### Key Columns Used
- Customer ID
- Order ID
- Order Date
- Region
- Category
- Sales
- Profit
- Returned

---

## Notes
- Customers are deduplicated on `Customer ID`
- Returns are merged and flagged with `Returned_Flag`
- Date parsing uses MM/DD/YY format

---

## Future Improvements
- Add download/export features
- Add product-level analysis
- Add return impact on profit visualization
- Deploy to Streamlit Cloud

---

## Author
Built for data analysis and visualization practice 🚀
