import joblib
import pandas as pd

# Load trained model
model = joblib.load("energy_model.pkl")

print("SMART ENERGY CONSUMPTION PREDICTOR")
print("=" * 40)

# Get user inputs
temperature = float(input("Enter temperature (C): "))
humidity = float(input("Enter humidity (%): "))
num_devices = int(input("Enter number of devices: "))
hours = float(input("Enter operating hours per day: "))

# Prepare input data
data = pd.DataFrame([{
    "temperature": temperature,
    "humidity": humidity,
    "num_devices": num_devices,
    "hours": hours
}])

# Predict energy consumption
prediction = model.predict(data)

print("\n--- Prediction Result ---")
print(f"Estimated Energy Consumption: {prediction[0]:.2f}")