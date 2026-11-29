from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    clean_path = Path("data/processed/downtime_clean.csv")
    out_dir = Path("reports/figures")
    out_dir.mkdir(parents=True, exist_ok=True)
    fig_path = out_dir / "downtime_by_reason.png"

    df = pd.read_csv(clean_path)

    summary = (
        df.groupby("reason_code", as_index=False)["duration_min"]
        .agg(total_min="sum", incidents="count")
        .sort_values("total_min", ascending=True)
    )

    plt.figure(figsize=(9, 5))
    bars = plt.barh(summary["reason_code"], summary["total_min"], color="#2b6cb0")

    plt.title("Total Machine Downtime by Reason Code", fontsize=13, fontweight="bold", pad=12)
    plt.xlabel("Total Downtime [minutes]")
    plt.ylabel("Reason Code")
    plt.grid(axis="x", linestyle="--", alpha=0.5)

    for bar, count in zip(bars, summary["incidents"]):
        width = bar.get_width()
        plt.text(
            width + max(summary["total_min"]) * 0.015,
            bar.get_y() + bar.get_height() / 2,
            f"{width:.0f} min ({count})",
            va="center",
            fontsize=9,
        )

    plt.xlim(0, max(summary["total_min"]) * 1.18)
    plt.tight_layout()
    plt.savefig(fig_path, dpi=150)
    plt.close()

    print(f"Zapisano wykres do: {fig_path}")


if __name__ == "__main__":
    main()
