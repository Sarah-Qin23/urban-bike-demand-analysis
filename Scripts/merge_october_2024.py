import pandas as pd

# 上下半月文件名（确保和文件夹里的名字一模一样）
file_1 = "2024_10_Oct_01-14.csv"
file_2 = "2024_10_Oct_15-31.csv"

# 读取
df1 = pd.read_csv(file_1)
df2 = pd.read_csv(file_2)

# 合并（上下拼接）
merged = pd.concat([df1, df2], ignore_index=True)

# 输出合并后的 raw 数据
out_file = "2024_10_Oct_raw.csv"
merged.to_csv(out_file, index=False)

print(f"✅ October merged rows: {len(merged):,}")
print(f"✅ Saved to: {out_file}")
