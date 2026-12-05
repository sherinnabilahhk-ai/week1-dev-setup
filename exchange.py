
# IDR to KRW Exchange Calculator

# Ask the user to enter the amount in IDR
idr = float(input("Enter amount in IDR: "))

# Ask the user to enter the exchange rate
rate = float(input("Enter exchange rate (1 IDR = ? KRW): "))

# Calculate the amount in KRW
krw = idr * rate

# Display the conversion result
print(f"Amount in KRW: {krw:.2f}")
