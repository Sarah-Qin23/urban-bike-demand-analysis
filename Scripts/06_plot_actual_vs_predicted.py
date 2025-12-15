import pandas as pd
import matplotlib.pyplot as plt

# 读取预测结果
df = pd.read_csv("2024_model_predictions.csv")

# 画散点图
plt.figure()
plt.scatter(df["actual_trip_count"], df["predicted_trip_count"])

# 画 45 度对角线
min_val = min(df["actual_trip_count"].min(), df["predicted_trip_count"].min())
max_val = max(df["actual_trip_count"].max(), df["predicted_trip_count"].max())
plt.plot([min_val, max_val], [min_val, max_val])

plt.xlabel("Actual Hourly Demand")
plt.ylabel("Predicted Hourly Demand")
plt.title("Figure 1: Actual vs Predicted Hourly Demand")

plt.show()
