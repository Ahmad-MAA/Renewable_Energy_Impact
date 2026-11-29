"""Save the README's charts into charts/, in the notebook's own plotting style.

Uses the same data, cleaning, baseline, scenarios and formula as
electricty_market.ipynb (sections 3 to 8), and the same plotting code: default
Matplotlib, 10 x 6 figures, circle markers, grid and legend. The only change is
that the history titles give the years actually plotted (2010-2023). Run it from
the repository folder:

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

raw_data = pd.read_csv(HERE / "Electrcity_dataset.csv")
raw_data.columns = ["Year", "Renewable Penetration (%)", "Wholesale Price (£/MWh)", "Demand (GWh)",
                    "Installed Renewable Capacity (MW)"]
cleaned_data = raw_data.dropna(subset=["Year", "Renewable Penetration (%)", "Wholesale Price (£/MWh)"]).copy()
cleaned_data["Year"] = cleaned_data["Year"].astype(int)

baseline_year = 2023  # the latest year with a renewables share (2024 has a price only)
baseline_data = cleaned_data[cleaned_data["Year"] == baseline_year].iloc[0]
baseline_price = baseline_data["Wholesale Price (£/MWh)"]
baseline_renewable_penetration = baseline_data["Renewable Penetration (%)"]

future_years = np.arange(2025, 2041)  # 2025 to 2040
scenarios = {
    "High Renewables": np.linspace(baseline_renewable_penetration, 90, len(future_years)),
    "Moderate Renewables": np.linspace(baseline_renewable_penetration, 70, len(future_years)),
    "Low Renewables": np.linspace(baseline_renewable_penetration, 50, len(future_years)),
}
reduction_rates = {"High Renewables": 0.03, "Moderate Renewables": 0.02, "Low Renewables": 0.01}
future_prices = {
    scenario: baseline_price * np.exp(-reduction_rates[scenario] * (penetration - baseline_renewable_penetration))
    for scenario, penetration in scenarios.items()
}
projections_df = pd.DataFrame({
    "Year": future_years,
    "High Renewables Price (£/MWh)": future_prices["High Renewables"],
    "Moderate Renewables Price (£/MWh)": future_prices["Moderate Renewables"],
    "Low Renewables Price (£/MWh)": future_prices["Low Renewables"],
})

first, last = cleaned_data["Year"].min(), cleaned_data["Year"].max()


def save(name):
    OUT.mkdir(exist_ok=True)
    plt.savefig(OUT / name, dpi=150, bbox_inches="tight")
    plt.close()


# ---- Section 5: historical trends (the notebook's code) ----------------------

plt.figure(figsize=(10, 6))
plt.plot(cleaned_data["Year"], cleaned_data["Renewable Penetration (%)"], label="Renewable Penetration (%)", marker="o")
plt.title(f"Historical Renewable Penetration ({first}–{last})")
plt.xlabel("Year")
plt.ylabel("Renewable Penetration (%)")
plt.grid(True)
plt.legend()
save("history_renewables.png")

plt.figure(figsize=(10, 6))
plt.plot(cleaned_data["Year"], cleaned_data["Wholesale Price (£/MWh)"], label="Wholesale Price (£/MWh)", marker="o",
         color="orange")
plt.title(f"Historical Wholesale Electricity Prices ({first}–{last})")
plt.xlabel("Year")
plt.ylabel("Wholesale Price (£/MWh)")
plt.grid(True)
plt.legend()
save("history_prices.png")

# ---- Section 7: the scenarios' renewables paths (same style) ---------------------

plt.figure(figsize=(10, 6))
for scenario, penetration in scenarios.items():
    plt.plot(future_years, penetration, label=scenario, marker="o")
plt.title("Renewable Penetration Scenarios (2025–2040)")
plt.xlabel("Year")
plt.ylabel("Renewable Penetration (%)")
plt.grid(True)
plt.legend()
save("scenario_renewables.png")

# ---- Section 8: projections (the notebook's code) -----------------------------

plt.figure(figsize=(10, 6))
plt.plot(projections_df["Year"], projections_df["High Renewables Price (£/MWh)"], label="High Renewables", marker="o")
plt.plot(projections_df["Year"], projections_df["Moderate Renewables Price (£/MWh)"], label="Moderate Renewables",
         marker="o")
plt.plot(projections_df["Year"], projections_df["Low Renewables Price (£/MWh)"], label="Low Renewables", marker="o")
plt.title("Projected Wholesale Electricity Prices (2025–2040)")
plt.xlabel("Year")
plt.ylabel("Wholesale Price (£/MWh)")
plt.grid(True)
plt.legend()
save("price_projections.png")

# ---- Print what was drawn, to compare with the notebook -----------------------------

table = projections_df.set_index("Year").round(2)
table.columns = ["High", "Moderate", "Low"]
print(f"Baseline {baseline_year}: £{baseline_price:.2f}/MWh, {baseline_renewable_penetration:.1f}% renewables")
print(table.loc[[2025, 2030, 2035, 2040]].to_string())
print(f"Charts written to {OUT}")
