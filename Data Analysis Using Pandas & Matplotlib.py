import pandas as pd
import matplotlib.pyplot as plt
import os
import warnings

warnings.filterwarnings("ignore")

# Get the directory where this Python file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Create full path to CSV file
CSV_FILE = os.path.join(BASE_DIR, "students.csv")

# Load CSV file
data = pd.read_csv(CSV_FILE)

# Display first few rows
print("First 5 rows of the dataset:")
print(data.head())

# Basic statistics
print("\nBasic Statistics:")
print("Average Marks:", data["Marks"].mean())
print("Maximum Marks:", data["Marks"].max())
print("Minimum Marks:", data["Marks"].min())

# Bar Chart
plt.figure()
plt.bar(data["Name"], data["Marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Bar Chart")
plt.show()

# Scatter Plot
plt.figure()
plt.scatter(data["Age"], data["Marks"])
plt.xlabel("Age")
plt.ylabel("Marks")
plt.title("Age vs Marks")
plt.show()

# Heatmap using correlation
plt.figure()
correlation = data[["Age", "Marks"]].corr()
plt.imshow(correlation, cmap="hot")
plt.colorbar()
plt.xticks(range(len(correlation.columns)), correlation.columns)
plt.yticks(range(len(correlation.columns)), correlation.columns)
plt.title("Correlation Heatmap")
plt.show()
