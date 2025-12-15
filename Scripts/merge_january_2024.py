import pandas as pd

# 上下半月文件名（必须和文件夹里的名字一模一样）
file_1 = "2024_01_Jan_01-14.csv"
file_2 = "2024_01_Jan_15-31.csv"

# 读取
df1 = pd.read_csv(file_1)
df2 = pd.read_csv(file_2)

# 合并（上下拼接）
merged = pd.concat([df1, df2], ignore_index=True)

# 输出合并后的 raw 数据
out_file = "2024_01_Jan_raw.csv"
merged.to_csv(out_file, index=False)

print(f"✅ January merged rows: {len(merged):,}")
print(f"✅ Saved to: {out_file}")
print("✅ Merging January 2024 data...")
import pandas as pd

# 输入/输出文件（都在同一个 Jan 文件夹里）
RAW_FILE = "2024_01_Jan_raw.csv"
OUT_FILE = "2024_01_Jan_clean.csv"

def main():
    # 1) 读取 raw
    df = pd.read_csv(RAW_FILE)

    # 2) 标准化列名（可选，但推荐）
    df.columns = (
        df.columns
          .str.strip()
          .str.lower()
          .str.replace(" ", "_")
          .str.replace("-", "_")
    )

    # 3) 你的这份数据关键列（根据你给的列名，写死，避免再找不到）
    start_col = "start_date"
    end_col = "end_date"
    dur_col = "total_duration_(ms)"   # 单位：毫秒

    # 4) 如果缺列，直接报出有哪些列（防止默默跑错）
    for c in [start_col, end_col, dur_col]:
        if c not in df.columns:
            raise ValueError(f"❌ 缺少列: {c}. 当前列名为：{list(df.columns)}")

    # 5) 类型转换
    df[start_col] = pd.to_datetime(df[start_col], errors="coerce")
    df[end_col] = pd.to_datetime(df[end_col], errors="coerce")
    df[dur_col] = pd.to_numeric(df[dur_col], errors="coerce")

    # 6) 删除关键字段缺失
    df = df.dropna(subset=[start_col, end_col, dur_col])

    # 7) 删除明显异常：duration <= 0
    df = df[df[dur_col] > 0]

    # 8) 删除超长异常：> 24 小时（毫秒）
    df = df[df[dur_col] <= 24 * 60 * 60 * 1000]

    # 9) 生成分析字段（后面画图/回归直接用）
    df["date"] = df[start_col].dt.date
    df["hour"] = df[start_col].dt.hour
    df["weekday"] = df[start_col].dt.day_name()

    # 10) 输出 clean
    df.to_csv(OUT_FILE, index=False)

    print(f"✅ Saved: {OUT_FILE}")
    print(f"✅ Rows after cleaning: {len(df):,}")
    print(f"ℹ️ Duration unit: milliseconds (total_duration_(ms))")

if __name__ == "__main__":
    main()
