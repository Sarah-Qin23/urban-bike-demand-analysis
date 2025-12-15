import pandas as pd

# 上下半月文件（确保和你文件夹里的名字一模一样）
file_1 = "2024_04_Apr_01-14.csv"
file_2 = "2024_04_Apr_15-30.csv"

# 读取
df1 = pd.read_csv(file_1)
df2 = pd.read_csv(file_2)

# 合并（上下拼接）
merged = pd.concat([df1, df2], ignore_index=True)

# 输出文件（合并后的“raw”数据）
out_file = "2024_04_Apr_raw.csv"
merged.to_csv(out_file, index=False)

print(f"✅ Merged rows: {len(merged):,}")
print(f"✅ Saved to: {out_file}")
