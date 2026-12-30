# SWYNEX Task 1 - Invoice Parser

## Overview
Python program to process invoice data, validate records, and separate valid and invalid invoices.

## Files
- sample-invoices.csv - input data (160 records)
- parse_invoice.py - main program
- parsed-invoices.csv - valid invoices output
- error-log.csv - invalid invoices with reason

## Validation Rules
- invoice_id, date, customer_code must not be empty
- quantity > 0
- unit_price > 0
- tax_rate between 0 and 100

## How to Run
python parse_invoice.py

## Output
Valid invoices: 160
Invalid invoices: 0