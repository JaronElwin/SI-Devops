# SimpleInterest.py

# Principal, Rate, Time
P = 10000  # Principal amount
R = 5      # Annual interest rate
T = 3      # Time in years

# Simple Interest
SI = (P * R * T) / 100

# Compound Interest
CI = P * ((1 + R / 100) ** T) - P

print(f"Simple Interest: ₹{SI}")
print(f"Compound Interest: ₹{round(CI, 2)}")