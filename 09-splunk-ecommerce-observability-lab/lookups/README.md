# 🔎 Lookup Configuration (`prices.csv`)

This lookup table enriches web purchase events (`access_combined_wcookie`) using `productId` as the matching key.

## 📦 Source
Part of the official Splunk sample dataset (`Prices.csv.zip` / Buttercup Games). Raw archive files are not committed to this repository.

## 🧾 Schema
- `productId` — Unique product identifier (join key with Splunk events).
- `product_name` — Display name of the product.
- `price` — Standard retail price.
- `sale_price` — Discounted / promotional price.
- `Code` — Internal product code.

## ⚙️ Setup in Splunk Free
1. Extract `prices.csv` from `Prices.csv.zip`.
2. Go to **Settings > Lookups > Lookup table files > Add new**.
3. Select destination app **search**, upload `prices.csv`, and name it `prices.csv`.
4. *(Optional)* Create a **Lookup definition** named `prices_lookup` pointing to `prices.csv`.