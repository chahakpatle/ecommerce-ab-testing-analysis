# E-commerce A/B Testing Analysis

This project analyzes an e-commerce product page A/B test using Python and Power BI.

## Project Goal

The goal is to evaluate whether a redesigned e-commerce product page improved user conversion compared with the original page.

## Dataset

Dataset source: [Kaggle - ecommerce_conversion_ab_test_data](https://www.kaggle.com/datasets/surajatiitb/ecommerce-conversion-ab-test-data)

The raw dataset is not included in this repository. To reproduce the analysis, download the dataset from Kaggle and place it here:

```text
data/raw/ecommerce_conversion_ab_test_data.csv



## Phase 2: Data Cleaning and Exploratory Data Analysis

In Phase 2, the raw dataset was cleaned and prepared for deeper A/B testing analysis.

Cleaning steps completed:

- Renamed unclear columns for readability
- Converted the `date` column to datetime format
- Created readable labels for control and treatment groups
- Created readable labels for logged-in status
- Created user type labels for new and returning users
- Created a broader `device_segment` field for mobile vs desktop analysis
- Checked missing values, duplicate rows, date validity, and conversion values
- Saved a cleaned dataset to `data/processed/cleaned_ab_test_data.csv`

Data quality findings:

- No missing values were found
- No invalid dates were found
- Conversion values only contained `0` and `1`
- Duplicate rows were retained because the dataset does not include a unique user or session ID

EDA findings:

- Treatment conversion rate was higher than control overall
- Treatment performed better across both mobile and desktop segments
- Treatment performed better across Android, Desktop, iPhone, and Mobile Web
- Treatment performed better for both new and returning users
- Mobile users represented 76.46% of sessions
- Mobile Web represented 47.97% of sessions, making it the largest device type