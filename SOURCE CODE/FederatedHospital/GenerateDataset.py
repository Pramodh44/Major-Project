import pandas as pd
import numpy as np

# Define number of records
num_records = 10000

# Generate synthetic data
np.random.seed(42)
data = {
    "Patient_ID": np.arange(1, num_records + 1),
    "Age": np.random.randint(18, 90, num_records),
    "Gender": np.random.choice(["Male", "Female"], num_records),
    "Diabetes": np.random.choice([0, 1], num_records, p=[0.85, 0.15]),
    "Hypertension": np.random.choice([0, 1], num_records, p=[0.80, 0.20]),
    "Symptoms": np.random.choice(["Cough", "Fever", "Fatigue", "Headache"], num_records),
    "Diagnosis": np.random.choice(["Flu", "COVID-19", "Pneumonia", "Migraine"], num_records),
    "Treatment": np.random.choice(["Medication", "Rest", "Physiotherapy"], num_records),
    "Hospital_ID": np.random.randint(1, 11, num_records)  # Simulating 10 hospitals
}

# Create DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv("Indian_Hospital.csv", index=False)
print("Synthetic dataset.csv generated successfully!")
