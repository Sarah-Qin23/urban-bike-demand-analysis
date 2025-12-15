import pandas as pd

# 读取小时级需求数据
df = pd.read_csv("2024_hourly_demand.csv")

# 确保 date 是 datetime
df["date"] = pd.to_datetime(df["date"])

# 添加时间特征
df["weekday"] = df["date"].dt.weekday      # 0=Mon, ..., 6=Sun
df["is_weekend"] = df["weekday"].isin([5, 6]).astype(int)
df["month"] = df["date"].dt.month

# 保存结果
df.to_csv("2024_hourly_demand_features.csv", index=False)

print("Feature file saved as 2024_hourly_demand_features.csv")
print(df.head())

