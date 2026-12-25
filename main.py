print("SMART ENERGY CONSUMPTION PREDICTION")
print("=" * 45)

# Environmental conditions
temperature = float(input("Enter temperature (C): "))
humidity = float(input("Enter humidity (%): "))

# Electrical appliances
num_devices = int(input("Enter number of devices: "))
hours = float(input("Enter operating hours per day: "))

# Display collected information
print("\n--- Environmental Conditions ---")
print("Temperature:", temperature, "C")
print("Humidity:", humidity, "%")

print("\n--- Electrical Information ---")
print("Number of devices:", num_devices)
print("Operating hours:", hours)