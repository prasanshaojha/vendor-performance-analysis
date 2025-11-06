
# 📦 Vendor Performance Analytics  
### End-to-End SQL + Python + EDA Project

This project analyzes vendor performance using multiple datasets from an inventory and sales system.  
It covers **data ingestion → SQL transformation → Python cleaning → EDA → KPI generation → insights**.

---

## ✅ 1. Project Overview
The main objective of this project is to evaluate vendor efficiency, profitability, pricing accuracy, inventory movement, and contribution to sales.  
Data from **6 different sources** is combined, cleaned, transformed, and analyzed using:

- **SQL (CTEs, joins, aggregations)**
- **Python (Pandas, NumPy, SciPy)**
- **Matplotlib & Seaborn (EDA visualizations)**

---

## ✅ 2. Dataset Summary

| Dataset | Description |
|--------|-------------|
| `begin_inventory` | Opening quantity & values |
| `end_inventory` | Closing stock details |
| `purchases` | Purchase transactions |
| `purchase_prices` | Price catalog & volume pricing |
| `sales` | Sales quantity, dollars, tax |
| `vendor_invoice` | Freight & invoice-level costs |

These datasets are inserted into SQL Server for transformation.

---

## ✅ 3. SQL Transformation Layer (summary_table)

A consolidated dataset is created using **Common Table Expressions (CTEs)** and multiple joins.


Below is the visualization used in the project:
![alt text](image.png)