"""
This script reads a CSV file containing simulation results from OpenRadioss 
and visualizes the data using Matplotlib.
"""
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

csv_filename = 'FEMMeshGmshT01.csv'

print(f"--- Starting visualization of '{csv_filename}' ---")

# 1. Check if file exists
if not os.path.exists(csv_filename):
    print(f"Error: The file '{csv_filename}' was not found.")
    exit()

# 2. Read the CSV file into a pandas DataFrame
try:
    # We assume the first row contains headers.
    df = pd.read_csv(csv_filename)
    
    # Optional: Print the first 5 rows to verify data loaded correctly
    #print("Data loaded successfully. First 5 rows:")
    #print(df.head())
    print("\nColumns found:", df.columns.tolist())
    print(df.columns)

except Exception as e:
    print(f"Failed to read CSV file: {e}")
    exit()

# 3. Define what to plot
# Assumption: The 1st column (index 0) is the X-axis (usually Time)
x_column_name = df.columns[0]
x_data = df[x_column_name]

# Assumption: We want to plot all remaining columns against Time
remaining_columns = df.columns[1:13]

# 4. Create the plot using Matplotlib
plt.figure(figsize=(10, 6)) # Set plot size (width, height in inches)

# Loop through remaining columns and plot each line
for col_name in remaining_columns:
    plt.plot(x_data, df[col_name], label=col_name, linewidth=2)

# 5. Styling the plot
plt.title('OpenRadioss Simulation Results', fontsize=14, fontweight='bold')
plt.xlabel(x_column_name, fontsize=12)
plt.ylabel('Magnitude', fontsize=12)
plt.grid(True, which='both', linestyle='--', linewidth=0.5)
plt.legend(fontsize=10) # Add the legend so we know which line is which
plt.tight_layout()      # Adjust layout to prevent clipping labels

# 6. Display plot
print("Displaying plot...")
plt.show()
