import pandas as pd

RAW_FILE = "2024_08_Aug_raw.csv"
OUT_FILE = "2024_08_Aug_clean.csv"

def main():
    df = pd.read_csv(RAW_FILE)

    df.columns = (
        df.columns
          .str.strip()
          .str.lower()
          .str.replace(" ", "_")
          .str.replace("-", "_")
    )

    print("Columns:", list(df.columns))

    start_col = "start_date"
    end_col = "end_date"

    if "total_duration_(ms)" in df.columns:
        dur_col = "total_duration_(ms)"
        max_24h = 24 * 60 * 60 * 1000
    elif "total_duration" in df.columns:
        dur_col = "total_duration"
        max_24h = 24 * 60 * 60
    else:
        raise ValueError("❌ 找不到 duration 列。")

    df[start_col] = pd.to_datetime(df[start_col], errors="coerce")
    df[end_col] = pd.to_datetime(df[end_col], errors="coerce")
    df[dur_col] = pd.to_numeric(df[dur_col], errors="coerce")

    df = df.dropna(subset=[start_col, end_col, dur_col])
    df = df[df[dur_col] > 0]
    df = df[df[dur_col] <= max_24h]

    df["date"] = df[start_col].dt.date
    df["hour"] = df[start_col].dt.hour
    df["weekday"] = df[start_col].dt.day_name()

    df.to_csv(OUT_FILE, index=False)

    print("✅ August clean 完成")
    print(f"✅ 输出文件: {OUT_FILE}")
    print(f"✅ 行数: {len(df):,}")
    print(f"ℹ️ Used duration col: {dur_col}")

if __name__ == "__main__":
    main()
