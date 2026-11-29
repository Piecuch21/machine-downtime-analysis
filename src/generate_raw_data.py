from pathlib import Path
import random
import pandas as pd


def main() -> None:
    random.seed(42)
    out_path = Path("data/raw/downtime_logs.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    machines = ["CNC-01", "CNC-02", "AGV-01", "AGV-02", "PRESS-01", "WELD-03"]
    reasons = [
        "SENSOR_FAULT",
        "OVERHEAT",
        "MATERIAL_SHORTAGE",
        "COMM_TIMEOUT",
        "TOOL_WEAR",
    ]

    rows = []
    base_ts = pd.Timestamp("2026-10-01 06:00:00")

    for i in range(1, 121):
        ts = base_ts + pd.Timedelta(hours=i * 3, minutes=random.randint(0, 45))
        machine = random.choice(machines)
        reason = random.choice(reasons)
        duration = round(random.uniform(5, 180), 1)

        # Celowe "brudy" do późniejszego czyszczenia w pandas
        if i % 15 == 0:
            machine = f"  {machine.lower()} "
        if i % 12 == 0:
            reason = ""
        if i % 18 == 0:
            duration = -12.5
        if i % 23 == 0:
            duration = 2880.0
        if i % 19 == 0:
            ts_str = "niepoprawna_data"
        else:
            ts_str = ts.strftime("%Y-%m-%d %H:%M:%S")

        rows.append(
            {
                "log_id": i,
                "machine_id": machine,
                "start_time": ts_str,
                "duration_min": duration,
                "reason_code": reason,
            }
        )

    # 4 zduplikowane wiersze
    rows.append(rows[3].copy())
    rows.append(rows[10].copy())
    rows.append(rows[25].copy())
    rows.append(rows[40].copy())

    df = pd.DataFrame(rows)
    df.to_csv(out_path, index=False)
    print(f"Wygenerowano {len(df)} wierszy w: {out_path}")


if __name__ == "__main__":
    main()
