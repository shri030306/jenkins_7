import sys

if len(sys.argv) != 2:
    print("Usage: python electricity_bill.py <units>")
    sys.exit(1)

units = int(sys.argv[1])

rate_per_unit = 5


bill = units * rate_per_unit

print("\n--- Electricity Bill ---")
print("Units Consumed:", units)
print("Rate per Unit: ₹", rate_per_unit)
print("Final Bill: ₹", bill)
