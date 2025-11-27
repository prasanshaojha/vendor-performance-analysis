
# 📦 Vendor Performance Analytics  
### End-to-End SQL + Python + EDA Project

This project analyzes vendor performance using multiple datasets from an inventory and sales system.  
Final Analysis: 
1) Identifying Brands that needs Promotional or Pricing Adustments which exhibit lower sales performance but higher profit margins
2) Which Vendors and brands demonstrate the highest sales performance?
3) Which Vendors contribute the most to Total Purchase Dollars?
4) How much of total procurement is dependent on the top vendors?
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

Outlier Visualization: 
![alt text](image1.png)

correlation between numerical column:
![alt text](heatmap.png)


## Identify Brands that needs Promotional or Pricing Adustments which exhibit lower sales performance but higher profit margins
![alt text](image-1.png)

## which vendors and brands demostrate the highest sales performance ?
![alt text](image-2.png)

## Which Vendors contribute the most to Total Purchase Dollars?
![alt text](image-3.png)

## How much of total procurement is dependent on the top vendors?
![alt text](image-4.png)

## Is there a significant difference in profit margins between top-performing and low-performing vendors?
![alt text](image-5.png)
### Conclusion of Hypothesis Testing 
: There is a significant difference in profit Margins between top and low-performing vendors