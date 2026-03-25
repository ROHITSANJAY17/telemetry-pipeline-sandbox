import pandas as pd
import os
import matplotlib.pyplot as plt

# Check if the log exists
if not os.path.exists("flight_log.csv"):
    print("Error: No flight log found. Run the C++ generator first.")
    exit()

print("--- Parsing Flight Log ---")
# Read the CSV using Pandas
df = pd.read_csv("flight_log.csv")

# --- NEW: Software Filter (Moving Average) ---
# We use a window of 5 data points to average out the sensor noise
window_size = 5
df['filtered_altitude'] = df['altitude_m'].rolling(window=window_size).mean()

# Basic Data Analysis
max_alt = df['altitude_m'].max()
min_alt = df['altitude_m'].min()
avg_alt = df['altitude_m'].mean()

print(f"Data points analyzed: {len(df)}")
print(f"Average Altitude: {avg_alt:.2f} m")
print(f"Max Deviation (Raw): {(max_alt - min_alt):.2f} m")
print("--------------------------")

# --- Data Visualization ---
print("Generating flight data plot...")

# Create the plot
plt.figure(figsize=(10, 5))

# Plot 1: The raw, noisy data (light blue, slightly transparent)
plt.plot(df['timestamp_ms'], df['altitude_m'], color='lightblue', linestyle='-', marker='.', markersize=4, label='Raw Sensor Data', alpha=0.7)

# Plot 2: The filtered, smooth data (dark blue, thicker line)
plt.plot(df['timestamp_ms'], df['filtered_altitude'], color='darkblue', linestyle='-', linewidth=2, label=f'Filtered Data ({window_size}-pt Moving Avg)')

# Format the plot
plt.title('Simulated VTOL Hover: Raw vs. Filtered Altitude')
plt.xlabel('Time (ms)')
plt.ylabel('Altitude (m)')
plt.legend() # Adds a legend so we know which line is which
plt.grid(True)

# Save the plot as an image 
plt.savefig('flight_plot.png')
print("Plot saved successfully as 'flight_plot.png'.")