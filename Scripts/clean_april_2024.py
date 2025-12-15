import pandas as pd

RAW_FILE = "2024_04_Apr_raw.csv"
OUT_FILE = "2024_04_Apr_clean.csv"

def main():
    df = pd.read_csv(RAW_FILE)

    # 统一列名
    df.columns = (
        df.columns
          .str.strip()
          .str.lower()
          .str.replace(" ", "_")
          .str.replace("-", "_")
    )

    # 先打印列名（只为第一次确认，跑通后你可以删掉这行）
    print("Columns:", list(df.columns))

    # 尝试沿用 Jan 的列名习惯：start_date / end_date / total_duration_(ms)
    start_col = "start_date"
    end_col = "end_date"

    # April 可能和 Jan 一样，也可能只有 total_duration
    if "total_duration_(ms)" in df.columns:
        dur_col = "total_duration_(ms)"
        max_24h = 24 * 60 * 60 * 1000   # 毫秒
    elif "total_duration" in df.columns:
        dur_col = "total_duration"
        # 这里先假设是“秒”（如果跑完发现明显不对我再帮你改成分钟）
        max_24h = 24 * 60 * 60
    else:
        raise ValueError("❌ 找不到 duration 列（total_duration_(ms) 或 total_duration）。")

    # 转类型
    df[start_col] = pd.to_datetime(df[start_col], errors="coerce")
    df[end_col] = pd.to_datetime(df[end_col], errors="coerce")
    df[dur_col] = pd.to_numeric(df[dur_col], errors="coerce")

    # 删除关键字段缺失
    df = df.dropna(subset=[start_col, end_col, dur_col])

    # 清洗规则
    df = df[df[dur_col] > 0]
    df = df[df[dur_col] <= max_24h]

    # 派生字段
    df["date"] = df[start_col].dt.date
    df["hour"] = df[start_col].dt.hour
    df["weekday"] = df[start_col].dt.day_name()

    df.to_csv(OUT_FILE, index=False)

    print("✅ April clean 完成")
    print(f"✅ 输出文件: {OUT_FILE}")
    print(f"✅ 行数: {len(df):,}")
    print(f"ℹ️ Used duration col: {dur_col}")

if __name__ == "__main__":
    main()

