import duckdb
import os

# Conecta ao banco DuckDB
con = duckdb.connect("olist.duckdb")

# Pasta com os CSVs
DATA_PATH = "data"

# Mapeia nome da tabela para o arquivo CSV
tables = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "product_category_translation": "product_category_name_translation.csv",
}

print("Carregando tabelas no DuckDB...\n")

for table_name, file_name in tables.items():
    file_path = os.path.join(DATA_PATH, file_name)
    con.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT * FROM read_csv_auto('{file_path}')
    """)
    count = con.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    print(f" {table_name}: {count:,} linhas carregadas")

con.close()
print("Banco olist.duckdb criado com sucesso.")