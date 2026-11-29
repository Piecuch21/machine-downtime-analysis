from pathlib import Path
import pandas as pd


def main() -> None:
    raw_path = Path("data/raw/downtime_logs.csv")
    clean_path = Path("data/processed/downtime_clean.csv")
    clean_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(raw_path)
    raw_count = len(df)

    # 1. Standaryzacja identyfikatorów i kodów przyczyn
    df["machine_id"] = df["machine_id"].astype("string").str.strip().str.upper()
    df["reason_code"] = df["reason_code"].astype("string").str.strip().str.upper()
    df.loc[df["reason_code"].isin(["", "NAN", "NONE", "<NA>"]), "reason_code"] = pd.NA

    # 2. Konwersja daty oraz czasu trwania (błędne wartości staną się NaN / NaT)
    df["start_time"] = pd.to_datetime(df["start_time"], errors="coerce")
    df["duration_min"] = pd.to_numeric(df["duration_min"], errors="coerce")

    # 3. Usunięcie duplikatów (ten sam log_id lub to samo zdarzenie na maszynie)
    before_dedup = len(df)
    df = df.drop_duplicates(subset=["log_id"], keep="first")
    df = df.drop_duplicates(subset=["machine_id", "start_time", "duration_min"], keep="first")
    duplicates_removed = before_dedup - len(df)

    # 4. Walidacja poprawności rekordów
    # Zakładamy, że sensowny przestój mieści się w przedziale (0, 1440] minut (do 24h)
    valid_mask = (
        df["machine_id"].notna()
        & (df["machine_id"] != "<NA>")
        & (df["machine_id"] != "NAN")
        & df["start_time"].notna()
        & df["duration_min"].notna()
        & (df["duration_min"] > 0)
        & (df["duration_min"] <= 1440)
    )

    rejected_df = df[~valid_mask].copy()
    clean_df = df[valid_mask].copy()

    # 5. Uzupełnienie brakującej przyczyny jako jawna kategoria UNCLASSIFIED
    clean_df["reason_code"] = clean_df["reason_code"].fillna("UNCLASSIFIED")

    # 6. Dodanie pomocniczych kolumn analitycznych
    clean_df["date"] = clean_df["start_time"].dt.date
    clean_df["hour"] = clean_df["start_time"].dt.hour

    clean_df.to_csv(clean_path, index=False)

    print("=== RAPORT JAKOŚCI DANYCH ===")
    print(f"Wiersze surowe:          {raw_count}")
    print(f"Usunięte duplikaty:      {duplicates_removed}")
    print(f"Odrzucone błędne rekordy: {len(rejected_df)}")
    print(f"Wiersze po czyszczeniu:  {len(clean_df)}")
    print(f"Zapisano do:             {clean_path}")

    print("\n=== ŁĄCZNY CZAS PRZESTOJU WG PRZYCZYNY [min] ===")
    summary = (
        clean_df.groupby("reason_code", as_index=False)["duration_min"]
        .agg(incidents="count", total_min="sum", avg_min="mean")
        .sort_values("total_min", ascending=False)
    )
    summary["total_min"] = summary["total_min"].round(1)
    summary["avg_min"] = summary["avg_min"].round(1)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
