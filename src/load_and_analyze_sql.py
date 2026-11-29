from pathlib import Path
import sqlite3
import pandas as pd


def main() -> None:
    clean_csv = Path("data/processed/downtime_clean.csv")
    db_path = Path("data/processed/downtime.db")
    schema_path = Path("sql/schema.sql")
    queries_path = Path("sql/queries.sql")

    df = pd.read_csv(clean_csv)

    reasons_dim = pd.DataFrame(
        [
            ("SENSOR_FAULT", "Hardware / Sensors", "Błąd lub utrata sygnału czujnika"),
            ("OVERHEAT", "Thermal / Equipment", "Przegrzanie podzespołu lub napędu"),
            ("MATERIAL_SHORTAGE", "Logistics / Supply", "Brak materiału lub komponentu na stanowisku"),
            ("COMM_TIMEOUT", "Network / PLC", "Przekroczenie czasu komunikacji / sieci"),
            ("TOOL_WEAR", "Maintenance / Tooling", "Zużycie narzędzia lub elementu roboczego"),
            ("UNCLASSIFIED", "Data Quality / Other", "Nieokreślona przyczyna w logu źródłowym"),
        ],
        columns=["reason_code", "category", "description"],
    )

    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(schema_path.read_text(encoding="utf-8"))
        reasons_dim.to_sql("reason_codes", conn, if_exists="append", index=False)
        df[
            [
                "log_id",
                "machine_id",
                "start_time",
                "date",
                "hour",
                "duration_min",
                "reason_code",
            ]
        ].to_sql("downtime_events", conn, if_exists="append", index=False)
        conn.commit()

        raw_queries = queries_path.read_text(encoding="utf-8")
        queries = [q.strip() for q in raw_queries.split(";") if q.strip()]

        for idx, query in enumerate(queries, start=1):
            print(f"\n=== WYNIK ZAPYTANIA SQL #{idx} ===")
            result_df = pd.read_sql_query(query, conn)
            print(result_df.to_string(index=False))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
