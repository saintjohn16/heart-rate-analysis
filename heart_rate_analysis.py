
# Human Heart Rate Analysis Using Python

# Step 1: Import necessary libraries
import numpy as np
import matplotlib.pyplot as plt

# Step 2: Define sample heart rate measurements
heart_rates = [72, 75, 78, 80, 74, 76, 82, 79]

# Step 3: Calculate basic statistics
average_rate = np.mean(heart_rates)
maximum_rate = np.max(heart_rates)
minimum_rate = np.min(heart_rates)

# Step 4: Display the results
print("HEART RATE ANALYSIS")
print("-------------------")
print(f"Average heart rate: {average_rate:.2f} BPM")
print(f"Maximum heart rate: {maximum_rate} BPM")
print(f"Minimum heart rate: {minimum_rate} BPM")

standard_deviation = np.std(heart_rates)
print(f"Standard deviation: {standard_deviation:.2f} BPM")
