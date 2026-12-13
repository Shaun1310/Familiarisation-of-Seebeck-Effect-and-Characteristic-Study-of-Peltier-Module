"""Plot the voltage readings recorded in the project report
(report/shaun_bsc.pdf).

Usage (from the repository root):
    pip install matplotlib
    python scripts/plot_data.py

Figures are saved in the plots/ folder.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw to files, no window needed
import matplotlib.pyplot as plt

PLOTS_DIR = Path(__file__).resolve().parent.parent / "plots"

# ---------------------------------------------------------------------------
# Data copied from the report. Voltages in mV. Time in seconds unless noted.
# ---------------------------------------------------------------------------

# Experiment 1: Seebeck effect, junction heated, multimeter across free ends
SEEBECK = {
    "Cu-Al (strip)": ([1, 2, 3, 4, 5], [0.9, 1.0, 1.2, 1.5, 1.6]),
    "Cu-Al (rod)": ([1, 2, 3, 4, 5], [0.5, 0.6, 0.7, 0.8, 1.0]),
    "Fe-Cu": ([1, 2, 3, 4, 5], [15, 18, 20, 26, 30]),
}

# Experiment 2: Peltier module held in different zones of a flame
FLAME = {
    "Innermost zone": ([1, 2, 3, 4, 5, 6], [20, 23, 26, 30, 36, 42]),
    "Middle zone": ([1, 2, 3, 4, 5, 6], [50, 55, 60, 63, 65, 67]),
    "Outermost zone": ([1, 2, 3, 4, 5, 6], [70, 75, 80, 85, 90, 97]),
}

# Experiment 3: cardboard mask with a square opening over the module
AREA = {
    "4 cm opening": ([1, 2, 3, 4, 5, 6], [32, 34, 36, 40, 44, 47]),
    "3 cm opening": ([1, 2, 3, 4, 5, 6], [25, 26, 28, 29, 30, 32]),
    "2 cm opening": ([1, 2, 3, 4, 5], [17, 18, 19, 22, 23]),
    "1.5 cm opening": ([1, 2, 3, 4], [8, 10, 13, 15]),
    "Fully covered": ([1, 2, 3, 4], [2, 3, 4, 6]),
}

# Experiment 4: sunlight focused on the module with a convex lens
SUN_HOURS = ["10 AM", "11 AM", "12 PM", "1 PM", "2 PM", "3 PM", "4 PM"]
SUN = {
    "25 m above ground": [4.5, 12.5, 21.3, 35.3, 50.1, 45.2, 32.1],
    # The report prints 20.01 for the 12 PM ground reading; kept as recorded.
    "Ground level": [3.1, 10.8, 20.01, 33.6, 47.9, 40.8, 29.3],
}


def time_plot(series, title, filename):
    """Line plot of voltage against time for several conditions."""
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    for label, (t, v) in series.items():
        ax.plot(t, v, marker="o", label=label)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Voltage (mV)")
    ax.set_title(title)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / filename, dpi=150)
    plt.close(fig)


def sunlight_plot(filename):
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    for label, v in SUN.items():
        ax.plot(SUN_HOURS, v, marker="o", label=label)
    ax.set_xlabel("Time of day")
    ax.set_ylabel("Voltage (mV)")
    ax.set_title("Peltier module under focused sunlight")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / filename, dpi=150)
    plt.close(fig)


def main():
    PLOTS_DIR.mkdir(exist_ok=True)
    time_plot(SEEBECK, "Seebeck effect: voltage vs time", "seebeck.png")
    time_plot(FLAME, "Peltier module in different flame zones", "flame_zones.png")
    time_plot(AREA, "Peltier module with different heated openings", "heated_area.png")
    sunlight_plot("sunlight.png")
    print(f"Saved 4 figures in {PLOTS_DIR}")


if __name__ == "__main__":
    main()
