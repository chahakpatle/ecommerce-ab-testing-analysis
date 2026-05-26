import pandas as pd

file_path = r"C:\Projects\AB Testing\data\raw\ecommerce_conversion_ab_test_data.csv"

df = pd.read_csv(file_path)

print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nExperiment groups:")
print(df["TvC"].value_counts())

print("\nDevice types:")
print(df["device_type"].value_counts())

print("\nUser types:")
print(df["return_y_n"].value_counts())

print("\nConversion values:")
print(df["conversion"].value_counts())


print("\nOverall conversion by experiment group:")

overall_summary = df.groupby("TvC")["conversion"].agg(
    users="count",
    conversions="sum",
    conversion_rate="mean"
)

print(overall_summary)

control_rate = overall_summary.loc["C", "conversion_rate"]
treatment_rate = overall_summary.loc["V1", "conversion_rate"]

absolute_lift = treatment_rate - control_rate
relative_lift = absolute_lift / control_rate

print("\nControl conversion rate:", control_rate)
print("Treatment conversion rate:", treatment_rate)
print("Absolute lift:", absolute_lift)
print("Relative lift:", relative_lift)


print("\nConversion by device and experiment group:")

device_summary = df.groupby(["device_type", "TvC"])["conversion"].agg(
    users="count",
    conversions="sum",
    conversion_rate="mean"
)

print(device_summary)
print("\nDevice share of total users:")

device_share = df["device_type"].value_counts(normalize=True)

print(device_share)

print("\nDate range:")

df["date"] = pd.to_datetime(df["date"])

print("Start date:", df["date"].min())
print("End date:", df["date"].max())
print("Number of unique dates:", df["date"].nunique())