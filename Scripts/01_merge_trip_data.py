import pandas as pd

files = [
    "2024_01_Jan_clean.csv",
    "2024_04_Apr_clean.csv",
    "2024_08_Aug_clean.csv",
    "2024_10_Oct_clean.csv"
]

df_list = []

for f in files:
    df = pd.read_csv(f)
    df_list.append(df)

combined_df = pd.concat(df_list, ignore_index=True)

# 保存合并后的数据
combined_df.to_csv("2024_combined_trip_data.csv", index=False)

print("Merged file saved as 2024_combined_trip_data.csv")
print("Rows:", len(combined_df))
