
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def validate_file(file_path):
    if not file_path.exists():
        return "REJECTED: File not found"

    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required = [
            "component", "environment",
            "requests", "storage_gb", "unit_cost"
        ]

        if reader.fieldnames != required:
            return "REJECTED: Invalid or missing fields"

        rows = list(reader)

        if not rows:
            return "REJECTED: Empty file"

        for row in rows:
            try:
                if row["component"] not in [
                    "compute", "storage", "network"
                ]:
                    return "REJECTED: Invalid component"

                if row["environment"] not in ["local", "preview"]:
                    return "REJECTED: Invalid environment"

                for field in ["requests", "storage_gb", "unit_cost"]:
                    if float(row[field]) < 0:
                        return "REJECTED: Negative value"

            except (ValueError, TypeError, KeyError):
                return "REJECTED: Invalid or missing data"

        return f"ACCEPTED: {len(rows)} valid records"


print("===== RECOVERY VALIDATION TESTS =====")

# T01: Normal input
normal_file = ROOT / "output" / "recovered-data.csv"
print("T01 - Normal Input:", validate_file(normal_file))

# T02: Missing input
missing_file = ROOT / "working" / "missing-data.csv"
print("T02 - Missing Input:", validate_file(missing_file))

# T03: Constraint violation
invalid_file = ROOT / "working" / "invalid-data.csv"

invalid_file.write_text(
    "component,environment,requests,storage_gb,unit_cost\n"
    "compute,local,-100,5,20\n",
    encoding="utf-8"
)

print("T03 - Constraint Violation:", validate_file(invalid_file))

print("===== VALIDATION COMPLETED =====")
