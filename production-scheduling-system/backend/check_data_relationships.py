
import csv
from pathlib import Path
from collections import Counter

project = Path(__file__).resolve().parent.parent
raw = project / "data" / "raw"


def load_csv(filename):
    with open(raw / filename, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


capacity = load_csv("capacity_calendar_demo.csv")
readiness = load_csv("order_readiness_demo.csv")
lines = load_csv("production_lines_demo.csv")
routing = load_csv("routing_demo.csv")
jobs = load_csv("schedule_jobs_demo.csv")


print("\n========== DUPLICATE CHECKS ==========")

checks = {
    "Readiness Run IDs": [r["readiness_run_id"] for r in readiness],
    "Order Line IDs": [r["order_line_id"] for r in readiness],
    "Job IDs": [r["job_id"] for r in jobs],
    "Production Line IDs": [r["Line Id"] for r in lines],
}

for name, values in checks.items():
    duplicates = len(values) - len(set(values))
    print(f"{name}: {duplicates} duplicates")


print("\n========== RELATIONSHIP CHECKS ==========")

readiness_orders = {r["order_line_id"] for r in readiness}
readiness_skus = {r["sku_id"] for r in readiness}
production_line_ids = {r["Line Id"] for r in lines}
routing_skus = {r["Item No."] for r in routing}
routing_lines = {r["Eligible Line"] for r in routing}

print("Jobs without matching readiness orders:",
      sum(j["order_line_id"] not in readiness_orders for j in jobs))

print("Readiness SKUs without routing:",
      sum(r["sku_id"] not in routing_skus for r in readiness))

print("Routing lines without production-line match:",
      sum(r["Eligible Line"] not in production_line_ids for r in routing))

print("Scheduled lines without production-line match:",
      sum(j["line_id"] not in production_line_ids for j in jobs))


print("\n========== CAPACITY CHECKS ==========")

zero_capacity = sum(
    float(r["Capacity Qty"] or 0) == 0 for r in capacity
)

print("Zero-capacity records:", zero_capacity)
print("Total capacity records:", len(capacity))


print("\n========== STAGE VALUES ==========")

print("Production line stages:")
print(Counter(r["Stage ID"] for r in lines))

print("\nRouting stages:")
print(Counter(r["Stage ID"] for r in routing))


print("\n========== COMPLETED ==========")
