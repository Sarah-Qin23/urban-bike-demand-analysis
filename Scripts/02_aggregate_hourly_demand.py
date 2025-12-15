import pandas as pd

# 读取合并后的 trip-level 数据
df = pd.read_csv("2024_combined_trip_data.csv")

# 确保日期格式正确
df["date"] = pd.to_datetime(df["date"])

# 按 date + hour 聚合，计算每小时的租车次数
hourly_demand = (
    df.groupby(["date", "hour"])
      .size()
      .reset_index(name="trip_count")
)

# 保存小时级需求数据
hourly_demand.to_csv("2024_hourly_demand.csv", index=False)

print("Hourly demand file saved as 2024_hourly_demand.csv")
print("Rows:", len(hourly_demand))
