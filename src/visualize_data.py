import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('data/diabetic_data.csv')

df= df.drop_duplicates()

df= df.replace("?", np.nan)

readmission_count = df["readmitted"].value_counts()

#bar chart

plt.figure(figsize=(8, 5))

plt.bar(
    readmission_count.index,
    readmission_count.values
)

plt.title("Patient Readmission Status")
plt.xlabel("readmission Status")
plt.ylabel("Number of Encounters")

plt.tight_layout()
plt.show()


readmission_rate_age = pd.crosstab(
    df["age"],
    df["readmitted"],
    normalize="index"         
) *100

# Gives only 30-day readmission rate
readmission_under_30 = readmission_rate_age["<30"]

# Create chart
plt.figure(figsize=(10, 6))

plt.bar(
    readmission_under_30.index,
    readmission_under_30.values
)

plt.title("30-Day Readmission Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Readmission Rate (%)")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()