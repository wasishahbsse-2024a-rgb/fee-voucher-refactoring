# Fee Voucher Refactoring

This project calculates student fee vouchers and applies a 10% scholarship when a student's total fee is greater than 50,000.

## Refactoring notes

- `SCHOLARSHIP_LIMIT` and `SCHOLARSHIP_PERCENT` replace repeated hard-coded values.
- `calculate_total_fee()` calculates the fee for all courses.
- `calculate_scholarship()` decides whether a scholarship applies.
- `display_fee_voucher()` combines the calculations and prints one voucher.

The refactored version preserves the output of the legacy implementation for Ali, Sara, and Omar.

## Run

```bash
python fee_voucher.py
```

## Expected output

```text
Ali 4 15000 60000 6000.0 54000.0
Sara 3 18000 54000 5400.0 48600.0
Omar 2 12000 24000 0 24000
```
