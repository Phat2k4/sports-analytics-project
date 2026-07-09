import pandas as pd

def load_raw(path: str = "data/raw_data.csv") -> pd.DataFrame:
    return pd.read_csv(path)

def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    str_cols = df.select_dtypes(include="object").columns
    df[str_cols] = df[str_cols].apply(lambda col: col.str.strip())
    num_cols = ["games", "points", "assists", "rebounds", "minutes"]
    for col in num_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["name", "points", "team"])
    position_map = {"G": "Guard", "F": "Forward", "C": "Center"}
    df["position"] = df["position"].map(position_map).fillna(df["position"])
    return df.reset_index(drop=True)

def main():
    raw = load_raw()
    cleaned = clean(raw)
    cleaned.to_csv("data/cleaned_data.csv", index=False)
    print(f"Cleaned data: {len(cleaned)} rows saved to data/cleaned_data.csv")

if __name__ == "__main__":
    main()
