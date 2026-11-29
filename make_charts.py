"""Draw the README's charts into charts/.

Uses the same data, cleaning, baseline, scenarios and formula as
electricty_market.ipynb (sections 3 to 7), so the charts show the notebook's
numbers. Run it from the repository folder:

    python make_charts.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE / "charts"

# ---- The notebook's model (sections 3 to 7) --------------------------------

raw = pd.read_csv(HERE / "Electrcity_dataset.csv")
raw.columns = ["Year", "Renewables (%)", "Price (£/MWh)", "Demand (GWh)", "Capacity (MW)"]
history = raw.dropna(subset=["Year", "Renewables (%)", "Price (£/MWh)"]).copy()
history["Year"] = history["Year"].astype(int)

BASE_YEAR = 2023  # the latest year with a renewables share (2024 has a price only)
base = history[history["Year"] == BASE_YEAR].iloc[0]
P0 = float(base["Price (£/MWh)"])
R0 = float(base["Renewables (%)"])

years = np.arange(2025, 2041)
SCENARIOS = {
    # name: (renewables share reached in 2040, price sensitivity alpha)
    "High": (90, 0.03),
    "Moderate": (70, 0.02),
    "Low": (50, 0.01),
}
share = {name: np.linspace(R0, target, len(years)) for name, (target, _) in SCENARIOS.items()}
price = {name: P0 * np.exp(-alpha * (share[name] - R0)) for name, (_, alpha) in SCENARIOS.items()}

# ---- Style -------------------------------------------------------------------

SURFACE = "#fcfcfb"
INK = "#0b0b0b"
INK_2 = "#52514e"
GRID = "#e4e3df"
ACTUAL = "#3b3a37"  # history: neutral ink, so it never reads as a scenario
COLOUR = {"High": "#2a78d6", "Moderate": "#eb6834", "Low": "#1baf7a"}
MARKER = {"High": "o", "Moderate": "s", "Low": "^"}
SOURCE = "Data: UK government energy statistics (DESNZ).  Model: electricty_market.ipynb."

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK_2,
    "axes.linewidth": 0.8,
    "xtick.color": INK_2,
    "ytick.color": INK_2,
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
})


def tidy(ax):
    """Recessive axes: solid hairline grid on y, no box."""
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)


def titles(fig, title, subtitle):
    fig.text(0.06, 0.95, title, fontsize=12.5, fontweight="bold", color=INK, va="top")
    fig.text(0.06, 0.895, subtitle, fontsize=9.5, color=INK_2, va="top")
    fig.text(0.06, 0.025, SOURCE, fontsize=8, color=INK_2)


def end_label(ax, x, y, text):
    ax.annotate(text, (x, y), xytext=(8, 0), textcoords="offset points",
                va="center", fontsize=9.5, color=INK)


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, dpi=200)
    plt.close(fig)


# ---- 1. History: two measures, two panels (never two y-axes) -----------------

fig, (top, bottom) = plt.subplots(2, 1, figsize=(8.8, 6.4), sharex=True)
fig.subplots_adjust(left=0.08, right=0.93, top=0.83, bottom=0.11, hspace=0.32)
y, r, p = history["Year"], history["Renewables (%)"], history["Price (£/MWh)"]
titles(fig, f"Renewables rose from {r.iloc[0]:.1f}% to {r.iloc[-1]:.1f}%; prices spiked in the 2021–22 gas crisis",
       f"{y.iloc[0]}–{y.iloc[-1]}: the years the notebook models")

top.plot(y, r, color=ACTUAL, linewidth=1.5, marker="o", markersize=4.5, solid_capstyle="round")
top.set_title("Renewables' share of electricity generation (%)", loc="left", fontsize=9.5, color=INK)
top.set_ylim(0, 60)
end_label(top, y.iloc[-1], r.iloc[-1], f"{r.iloc[-1]:.1f}%")
top.annotate(f"{r.iloc[0]:.1f}%", (y.iloc[0], r.iloc[0]), xytext=(0, 9), textcoords="offset points",
             ha="center", fontsize=9.5, color=INK)

bottom.plot(y, p, color=ACTUAL, linewidth=1.5, marker="o", markersize=4.5, solid_capstyle="round")
bottom.set_title("Average wholesale electricity price (£/MWh)", loc="left", fontsize=9.5, color=INK)
bottom.set_ylim(0, 240)
peak = history.loc[history["Price (£/MWh)"].idxmax()]
bottom.annotate(f"£{peak['Price (£/MWh)']:.2f} in {int(peak.Year)}: the gas price crisis",
                (peak.Year, peak["Price (£/MWh)"]), xytext=(-10, -4), textcoords="offset points",
                ha="right", va="center", fontsize=9.5, color=INK)
end_label(bottom, y.iloc[-1], p.iloc[-1], f"£{p.iloc[-1]:.2f}")
bottom.set_xticks(range(history.Year.min(), history.Year.max() + 1, 1))
bottom.tick_params(axis="x", labelsize=8.5)
for ax in (top, bottom):
    tidy(ax)
save(fig, "history.png")

# ---- 2. Scenario inputs: how far renewables grow ----------------------------

def scenario_chart(series, ylabel, yticks, fmt, title, subtitle, name, baseline_note=None):
    fig, ax = plt.subplots(figsize=(8.8, 4.9))
    fig.subplots_adjust(left=0.08, right=0.86, top=0.80, bottom=0.14)
    titles(fig, title, subtitle)
    if baseline_note:
        ax.axhline(P0, color=INK_2, linewidth=0.8)
        ax.annotate(baseline_note, (years[0], P0), xytext=(0, 6), textcoords="offset points",
                    fontsize=8.5, color=INK_2)
    for name_, values in series.items():
        target, alpha = SCENARIOS[name_]
        ax.plot(years, values, color=COLOUR[name_], linewidth=2, marker=MARKER[name_], markersize=6,
                markevery=[0, 5, 10, 15], markeredgecolor=SURFACE, markeredgewidth=1.2,
                solid_capstyle="round", label=f"{name_} (to {target}% renewables, α = {alpha})")
        end_label(ax, years[-1], values[-1], f"{name_}: {fmt(values[-1])}")
    ax.set_ylim(yticks[0], yticks[-1])
    ax.set_yticks(yticks)
    ax.set_ylabel(ylabel)
    ax.set_xticks([2025, 2030, 2035, 2040])  # the marked years, as in the README's table
    ax.legend(loc="lower left", frameon=False, fontsize=8.5, labelcolor=INK)
    tidy(ax)
    save(fig, name)


scenario_chart(
    share, "Renewables' share of generation (%)", [0, 20, 40, 60, 80, 100], lambda v: f"{v:.0f}%",
    "The three scenarios: how far renewables grow by 2040",
    f"Each starts at the {BASE_YEAR} share ({R0:.1f}%) in 2025 and rises in a straight line",
    "scenario_renewables.png",
)

# ---- 3. Scenario results: projected prices ----------------------------------

scenario_chart(
    price, "Wholesale price (£/MWh)", [0, 30, 60, 90, 120], lambda v: f"£{v:.2f}",
    "Projected wholesale prices, 2025–2040",
    f"price = £{P0:.2f} × exp(−α × (renewables share − {R0:.1f}%))",
    "price_projections.png",
    baseline_note=f"{BASE_YEAR} baseline: £{P0:.2f}/MWh",
)

# ---- Print what was drawn, to compare with the notebook -----------------------

table = pd.DataFrame({name: price[name] for name in SCENARIOS}, index=years).round(2)
print(f"Baseline {BASE_YEAR}: £{P0:.2f}/MWh, {R0:.1f}% renewables")
print(table.loc[[2025, 2030, 2035, 2040]].to_string())
print(f"Charts written to {OUT}")
