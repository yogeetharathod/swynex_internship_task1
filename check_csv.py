import csv

with open("practice-data.csv", "r") as file:
    reader = csv.DictReader(file)

    print("Column names:", reader.fieldnames)

    rows = list(reader)

    print("Total records:", len(rows))

    print("First record:", rows[0] if rows else "No records found")