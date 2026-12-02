import pandas as pd
import numpy as np

#Load data
df = pd.read_csv('data/diabetic_data.csv')

#clean data
df = df.replace("?",np.nan)

#Remove duplicate rows
df = df.drop_duplicates()

df["readmission_30"]= df["readmitted"] == "<30"


print("\nAverage hospital stay by readmission status:")
print(df.groupby("readmitted")["time_in_hospital"].mean())

print("\nAverage Hospital Stay by age group:")
print(df.groupby("age")["time_in_hospital"].mean())

#readmission by age

readmission_rate_age = df.groupby("age")["readmission_30"].mean() * 100

print("\n 30 day readmission by age")
print(readmission_rate_age)

#readmission by race

readmission_rate_race = df.groupby("race")["readmission_30"].mean() * 100

print("\n30-day readmission by race")
print(readmission_rate_race)

#readmission by gender 

readmission_rate_gender = df.groupby("gender")["readmission_30"].mean() * 100

print("\n30-day readmission by gender")
print(readmission_rate_gender)

#readmission by  of patient visits
#
#-Previous inpatient visits

readmission_inpatient = df.groupby("number_inpatient")["readmission_30"].mean() * 100

print("\n30 day readmission by previous inpatient visits")
print(readmission_inpatient)

# Previous emergency visits
emergency_readmission = (
    df.groupby("number_emergency")["readmission_30"].mean() * 100
)

print("\n30 day readmission rate by emergency visits:")
print(emergency_readmission)


# Previous outpatient visits
outpatient_readmission = (
    df.groupby("number_outpatient")["readmission_30"].mean() * 100
)

print("\n 30 day readmission rate outpatient visits:")
print(outpatient_readmission)

# Medication change during hospitalization

med_change_readmission = (
    df.groupby("change")["readmission_30"].mean() * 100
)

print("\n Readmission by medication change:")
print(med_change_readmission)

#readmission by medication
print("\n Readmission rate by medication:")
insulin_readmission = df.groupby("insulin")["readmission_30"].mean() * 100


print(insulin_readmission)

metformin_readmission = df.groupby("metformin")["readmission_30"].mean() * 100


print(metformin_readmission)

glipizide_readmission = df.groupby("glipizide")["readmission_30"].mean() * 100

print(glipizide_readmission)



print(df["number_inpatient"].value_counts().sort_index())
print(df["number_emergency"].value_counts().sort_index())
print(df["number_outpatient"].value_counts().sort_index())
