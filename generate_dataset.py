import numpy as np
import pandas as pd

# Reproducibility
np.random.seed(42)

# Generate 1000 samples
n = 1000

temperature = np.random.uniform(15, 40, n)
humidity = np.random.uniform(20, 90, n)
num_devices = np.random.randint(1, 11, n)
hours = np.random.uniform(1, 24, n)

# Simulate energy consumption
noise = np.random.normal(0, 2, n)

energy_consumption = (
    num_devices * hours * 0.5
    + temperature * 0.2
    + humidity * 0.03
    + noise
)

# Create DataFrame
df = pd.DataFrame({
    "temperature": temperature,
    "humidity": humidity,
    "num_devices": num_devices,
    "hours": hours,
    "energy_consumption": energy_consumption
})

# Save dataset
df.to_csv("energy_dataset.csv", index=False)

print("Dataset generated successfully!")
print("Dataset shape:", df.shape)
print(df.head())