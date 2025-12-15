import pandas as pd

# 文件名（与该 .py 在同一个 Jan 文件夹）
RAW_FILE = "2024_01_Jan_raw.csv"
OUT_FILE = "2024_01_Jan_clean.csv"

# =========================
# January data cleaning
# =========================
def main():
    # 1. 读取 raw 数据
    df = pd.read_csv(RAW_FILE)

    # 2. 统一列名格式
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    # 3. 明确关键列（根据你的真实数据）
    start_col = "start_date"
    end_col = "end_date"
    dur_col = "total_duration_(ms)"   # 单位：毫秒

    # 4. 类型转换
    df[start_col] = pd.to_datetime(df[start_col], errors="coerce")
    df[end_col] = pd.to_datetime(df[end_col], errors="coerce")
    df[dur_col] = pd.to_numeric(df[dur_col], errors="coerce")

    # 5. 删除关键字段缺失
    df = df.dropna(subset=[start_col, end_col, dur_col])

    # 6. 删除异常值
    df = df[df[dur_col] > 0]                       # 非正时长
    df = df[df[dur_col] <= 24 * 60 * 60 * 1000]    # 超过 24 小时（毫秒）

    # 7. 派生变量（分析用）
    df["date"] = df[start_col].dt.date
    df["hour"] = df[start_col].dt.hour
    df["weekday"] = df[start_col].dt.day_name()

    # 8. 保存 clean 数据
    df.to_csv(OUT_FILE, index=False)

    print("✅ January clean 完成")
    print(f"✅ 输出文件: {OUT_FILE}")
    print(f"✅ 行数: {len(df):,}")

# 程序入口
if __name__ == "__main__":
    main()
