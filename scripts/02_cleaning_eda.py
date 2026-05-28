import pandas as pd


#loading the raw dataset

raw_file_path = r"C:\Projects\AB Testing\data\raw\ecommerce_conversion_ab_test_data.csv"

df = pd.read_csv(raw_file_path)

print("Raw dataset loaded successfully.")
print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())


#EDA + cleaning 
# 1st Renaming the columns since few of them are messy
print("\nOriginal column names:")
print(df.columns)

df = df.rename(columns={
    "TvC": "experiment_group",
    "login_y_n": "logged_in",
    "return_y_n": "returning_user"
})

print("\nCleaned column names:")
print(df.columns)

#
df["experiment_label"] = df["experiment_group"].map({
    "C": "Control",
    "V1": "Treatment"
})

df["logged_in_label"] = df["logged_in"].map({
    "y": "Logged In",
    "n": "Not Logged In"
})

df["user_type"] = df["returning_user"].map({
    "y": "Returning User",
    "n": "New User"
})

print("\nExperiment label counts:")
print(df["experiment_label"].value_counts())

print("\nLogged-in label counts:")
print(df["logged_in_label"].value_counts())

print("\nUser type counts:")
print(df["user_type"].value_counts())


#
df["device_segment"] = df["device_type"].map({
    "Mweb": "Mobile",
    "Iphone": "Mobile",
    "Android": "Mobile",
    "Desktop": "Desktop"
})

print("\nDevice segment counts:")
print(df["device_segment"].value_counts())

print("\nDevice segment share:")
print(df["device_segment"].value_counts(normalize=True))

# Next is  Data Quality Check
#Are there missing values?
#Are there duplicate rows?
#Are date values valid?
#Is conversion only 0/1?

print("\nMissing values by column:")
print(df.isna().sum())

print("\nNumber of duplicate rows:")
print(df.duplicated().sum())

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nDate quality check:")
print("Missing or invalid dates:", df["date"].isna().sum())
print("Start date:", df["date"].min())
print("End date:", df["date"].max())

print("\nConversion value check:")
print(df["conversion"].value_counts(dropna=False))

# The dataset does not include a unique user_id or session_id.
# Duplicate rows likely represent different sessions with the same attributes,
# so we keep them instead of dropping them.

print("\nEDA: Conversion summary by experiment group:")

experiment_summary = df.groupby("experiment_label")["conversion"].agg(
    sessions="count",
    conversions="sum",
    conversion_rate="mean"
).reset_index()

experiment_summary["conversion_rate"] = experiment_summary["conversion_rate"] * 100

print(experiment_summary)


#
#
#

print("\nEDA: Conversion summary by device segment and experiment group:")

device_segment_summary = df.groupby(
    ["device_segment", "experiment_label"]
)["conversion"].agg(
    sessions="count",
    conversions="sum",
    conversion_rate="mean"
).reset_index()

device_segment_summary["conversion_rate"] = (
    device_segment_summary["conversion_rate"] * 100
)

print(device_segment_summary)


#
#
#
print("\nEDA: Conversion summary by detailed device type and experiment group:")

device_type_summary = df.groupby(
    ["device_type", "experiment_label"]
)["conversion"].agg(
    sessions="count",
    conversions="sum",
    conversion_rate="mean"
).reset_index()

device_type_summary["conversion_rate"] = (
    device_type_summary["conversion_rate"] * 100
)

print(device_type_summary)

#
#
#

print("\nEDA: Conversion summary by user type and experiment group:")

user_type_summary = df.groupby(
    ["user_type", "experiment_label"]
)["conversion"].agg(
    sessions="count",
    conversions="sum",
    conversion_rate="mean"
).reset_index()

user_type_summary["conversion_rate"] = (
    user_type_summary["conversion_rate"] * 100
)

print(user_type_summary)

#
#

print("\nEDA: Daily conversion summary by experiment group:")

daily_summary = df.groupby(
    ["date", "experiment_label"]
)["conversion"].agg(
    sessions="count",
    conversions="sum",
    conversion_rate="mean"
).reset_index()

daily_summary["conversion_rate"] = daily_summary["conversion_rate"] * 100

print(daily_summary.head(10))


#
#
processed_file_path = r"C:\Projects\AB Testing\data\processed\cleaned_ab_test_data.csv"

df.to_csv(processed_file_path, index=False)

print("\nCleaned dataset saved to:")
print(processed_file_path)