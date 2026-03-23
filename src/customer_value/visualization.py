from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def plot_segment_profiles(segmented_rfm: pd.DataFrame, output: str | Path) -> None:
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    profile = segmented_rfm.groupby("segment")[["recency", "frequency", "monetary"]].median()
    ax = profile.plot(kind="bar", figsize=(8, 4))
    ax.set_title("Median RFM profile by segment")
    ax.set_xlabel("Segment")
    ax.set_ylabel("Feature value")
    plt.tight_layout()
    plt.savefig(output, dpi=160)
    plt.close()


def plot_cohort_retention(retention: pd.DataFrame, output: str | Path) -> None:
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    image = ax.imshow(retention.fillna(0).to_numpy(), aspect="auto", vmin=0, vmax=1)
    ax.set_title("Monthly cohort retention")
    ax.set_xlabel("Cohort month index")
    ax.set_ylabel("Acquisition cohort")
    fig.colorbar(image, ax=ax, label="Retention")
    plt.tight_layout()
    plt.savefig(output, dpi=160)
    plt.close()
