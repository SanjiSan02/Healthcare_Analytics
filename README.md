# Diabetic readmission analysis

Analyzed data of diabetic patients using Python and Power BI to identify patterns, trends, and factors associated with 30-day hospital readmissions.
This analysis was done to understand what caused the readmission of diabetic patients.

The goal of this project was to explore patient characteristics and diabetes-related medication information to better understand patterns associated with 30-day hospital readmissions.

## Data

The analysis uses the Diabetes 130-US Hospitals for Years 1999–2008 dataset.

The dataset contains hospital encounter information for patients with diabetes, including demographic characteristics, diagnoses, and medication information.

## Tools & Technologies

- **Python:** Data cleaning and exploratory data analysis
- **Pandas:** Data manipulation and analysis
- **NumPy:** Numerical operations
- **Power BI:** Data visualization and dashboard development

## Data Cleaning & Preparation

- Checked for and removed duplicate records.
- Identified missing values and handled unknown values.
-Created a variable to identify patients readmitted within 30 days of discharge.
- Prepared relevant demographic and medication variables for analysis.

## Exploratory Data Analysis

The analysis focused on relationships between 30-day readmission and:

- Gender
- Race
- Age groups
- Diabetes-related medication changes
- Insulin medication changes

## Key Findings

- Female patients had a 30-day readmission rate of 11.25%, compared with 11.06% for male patients.
- Patients aged 20–30 had the highest observed readmission rate at 14.24%.
- Encounters involving medication changes had an 11.82% readmission rate, compared with 10.59% for encounters without medication changes.
- Encounters involving insulin dosage reductions had a 13.9% readmission rate, compared with 10.04% for encounters without insulin changes.

## Dashboard Preview

### Main Dashboard

![Diabetes Readmission Dashboard](images/dashboard.png)

## Limitations

- **Association vs. causation:** Observed relationships do not establish that a particular factor causes readmission.
- **Repeated patient encounters:** Some patients have multiple hospital encounters, so the analysis represents encounters rather than unique individuals.
- **Uneven demographic representation:** Smaller demographic groups may have less reliable readmission estimates.
- **Historical data:** The dataset covers hospital encounters from 1999–2008 and may not reflect current healthcare practices.

## Conclusion

This project explored patterns associated with 30-day hospital readmissions among diabetic patients using Python and Power BI. The analysis highlighted differences across demographic groups and medication-related variables.

## Data Source

**Dataset:** Diabetes 130-US Hospitals for Years 1999-2008.

**Dataset Link:** (https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008)

**Reference** 

Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). Diabetes 130-US Hospitals for Years 1999-2008 [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J.
The findings provide an exploratory view of readmission patterns while recognizing the limitations of the dataset and the importance of further investigation.

