import pandas as pd
from database import get_connection
from pathlib import Path

# Connect to SQL Server
connection = get_connection()

# Output directory
output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

# Tables to extract
tables = [
    "Orders",
    "Customers",
    "Products",
    "Regions",
    "Returns"
]

for table in tables:
    query = f"SELECT * FROM dbo.{table}"
    df = pd.read_sql(query, connection)

    # Save as CSV
    df.to_csv(output_dir / f"{table.lower()}.csv", index=False)

    print(f"{table}: {df.shape} | Saved successfully")

connection.close()

print("\nAll tables extracted successfully!")