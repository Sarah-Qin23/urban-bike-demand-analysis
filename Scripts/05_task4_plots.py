import pandas as pd

df = pd.read_csv("2024_hourly_demand_features.csv")

avg_hourly_bikes = (
    df.groupby("hour")["trip_count"]
      .mean()
      .reset_index()
)

print(avg_hourly_bikes.head())

avg_hourly_bikes.to_csv("avg_hourly_bikes_required.csv", index=False)
