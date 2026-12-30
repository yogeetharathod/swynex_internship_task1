import csv
from datetime import datetime

input_file = "practice-data.csv"
output_file = "parsed-invoices.csv"
log_file = "error-log.csv"

valid_rows = []
error_rows = []

required_fields = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row_number, row in enumerate(reader, start=2):
        try:
            # Check missing fields
            for field in required_fields:
                if not row.get(field):
                    raise ValueError(f"Missing {field}")

            # Convert data types
            invoice_date = datetime.strptime(
                row["date"], "%Y-%m-%d"
            ).date()

            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])
            tax_rate = float(row["tax_rate"])

            # Validate values
            if quantity <= 0:
                raise ValueError("Quantity must be positive")

            if unit_price < 0:
                raise ValueError("Unit price cannot be negative")

            if not 0 <= tax_rate <= 100:
                raise ValueError("Invalid tax rate")

            valid_rows.append({
                "invoice_id": row["invoice_id"],
                "date": invoice_date.isoformat(),
                "customer_code": row["customer_code"],
                "quantity": quantity,
                "unit_price": unit_price,
                "tax_rate": tax_rate
            })

        except (ValueError, TypeError) as error:
            error_rows.append({
                "row_number": row_number,
                "error": str(error)
            })

# Save valid invoices
with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=required_fields
    )
    writer.writeheader()
    writer.writerows(valid_rows)

# Save error log
with open(log_file, "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=["row_number", "error"]
    )
    writer.writeheader()
    writer.writerows(error_rows)

print("Invoice processing completed!")
print("Valid invoices:", len(valid_rows))
print("Invalid invoices:", len(error_rows))
print("Output saved:", output_file)
print("Error log saved:", log_file)