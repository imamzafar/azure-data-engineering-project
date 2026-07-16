"""Generate a sample e-commerce orders CSV (with realistic mess: dupes + nulls)."""
import csv
import random
from datetime import datetime, timedelta

random.seed(42)
CATEGORIES = ["electronics", "clothing", "home", "books", "sports", "beauty"]
N = 5000

rows = []
start = datetime(2026, 6, 1)
for i in range(N):
    ts = start + timedelta(minutes=random.randint(0, 45 * 24 * 60))
    rows.append({
        "order_id": f"ORD-{100000 + i}",
        "customer_id": f"CUST-{random.randint(1, 800):04d}",
        "order_date": ts.strftime("%Y-%m-%d %H:%M:%S"),
        "category": random.choice(CATEGORIES),
        "quantity": random.randint(1, 5),
        "amount": round(random.uniform(5, 400), 2),
    })

# realistic mess: ~2% duplicate resends, ~1% null order_ids
rows += random.sample(rows, N // 50)
for r in random.sample(rows, N // 100):
    r = dict(r)
    r["order_id"] = ""
    rows.append(r)
random.shuffle(rows)

with open("orders_sample.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

print(f"wrote {len(rows)} rows -> orders_sample.csv")
