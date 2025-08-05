import csv, random, pathlib
from faker import Faker

ROWS = 1000
STATUSES = ["IN", "OUT"]
fake = Faker()

out_path = pathlib.Path("/data/inventory_unified.csv")
out_path.parent.mkdir(exist_ok=True)

with out_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["sku", "product_name", "quantity", "last_scanned", "status"])
    for i in range(1, ROWS + 1):
        writer.writerow([
            f"SKU{i:05d}",
            fake.word().title(),
            random.randint(1, 500),
            fake.date_time_between("-60d", "now").isoformat(sep=" "),
            random.choice(STATUSES)
        ])

print(f"✅ Mock CSV created with {ROWS} rows → {out_path}")
