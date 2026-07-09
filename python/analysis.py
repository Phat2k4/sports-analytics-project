import pandas as pd
from scipy import stats

def load_cleaned(path: str = "data/cleaned_data.csv") -> pd.DataFrame:
    return pd.read_csv(path)

def top_scorers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (
        df.groupby(["name", "team", "position"])["points"]
        .agg(total_points="sum", avg_points="mean")
        .reset_index()
        .sort_values("total_points", ascending=False)
        .head(n)
    )

def minutes_vs_points_correlation(df: pd.DataFrame) -> dict:
    valid = df[["minutes", "points"]].dropna()
    r, p_value = stats.pearsonr(valid["minutes"], valid["points"])
    return {"pearson_r": round(r, 4), "p_value": round(p_value, 6)}

def season_trend(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("season")["points"]
        .mean()
        .reset_index()
        .rename(columns={"points": "avg_points_per_game"})
    )

def main():
    df = load_cleaned()
    print("=== Top 10 Scorers ===")
    print(top_scorers(df).to_string(index=False))
    print("\n=== Minutes vs Points Correlation ===")
    corr = minutes_vs_points_correlation(df)
    print(f"Pearson r = {corr['pearson_r']}  (p = {corr['p_value']})")
    print("\n=== Season Scoring Trend ===")
    print(season_trend(df).to_string(index=False))

if __name__ == "__main__":
    main()
