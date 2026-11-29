# 📉 Impact of Renewable Energy on Wholesale Electricity Prices (Merit-Order Analysis)

This project looks at how a growing share of renewable electricity relates to wholesale electricity prices in Great
Britain. It then uses a simple **merit-order** model to project prices to 2040 under three scenarios.

## 🔍 Overview

Wind and solar have almost no running cost. When they generate, they push more expensive fossil-fuel plants out of the
supply stack, which tends to lower the wholesale price. This is the merit-order effect.

The notebook:

- explores the historical data for 2010–2023;
- sets its baseline from 2023, the latest year with complete data;
- projects prices for 2025–2040 under High, Moderate and Low renewables scenarios, with an exponential decay model.

## 📁 Project structure

```
Renewable_Energy_Impact/
├── Electrcity_dataset.csv     # yearly data, 2010–2024
├── electricty_market.ipynb    # analysis and projections
└── README.md
```

## 📊 Data

`Electrcity_dataset.csv` has one row per year:

| Column | Unit | What it is |
|---|---|---|
| Year | | 2010 to 2024 |
| Renewable Energy Penetration (%) | % | renewables' share of electricity generation |
| Average Wholesale Electricity Price (£/MWh) | £ per MWh | yearly average wholesale price |
| Demand (GWh) | GWh | yearly electricity demand (316,800 GWh, or 316.8 TWh, in 2023) |
| Installed Renewable Capacity (MW) | MW | renewable generating capacity |

- **Source:** UK government energy statistics, published on GOV.UK by the Department for Energy Security and Net Zero
  ([Statistics at DESNZ](https://www.gov.uk/government/organisations/department-for-energy-security-and-net-zero/about/statistics)).
- **2024 is partial:** only its price (£73.41/MWh) is filled in. The notebook drops rows that have no renewables share,
  so its analysis uses 2010–2023 (14 years).
- **Demand is in GWh.** The column used to be labelled MWh, but a year's UK demand is about 300–390 TWh. The notebook
  still renames this column "Demand (MWh)", but it doesn't use the column.
- DESNZ's generation and demand figures cover the whole UK. The wholesale market covers Great Britain.

## 🧮 Model

In each scenario, the renewables share rises in a straight line from the 2023 value (46.4%) in 2025 to a target in
2040. The price follows

```
P(t) = P0 × exp(−α × (R(t) − R0))
```

where `P0` = £97.30/MWh and `R0` = 46.4% are the 2023 values, and `R(t)` is the scenario's renewables share in year t.

| Scenario | Renewables share in 2040 | α (price sensitivity) |
|---|---|---|
| High | 90% | 0.03 |
| Moderate | 70% | 0.02 |
| Low | 50% | 0.01 |

## 📈 Results

Projected wholesale prices from the notebook, in £/MWh:

| Year | High | Moderate | Low |
|---|---|---|---|
| 2025 | 97.30 | 97.30 | 97.30 |
| 2030 | 62.92 | 83.13 | 96.14 |
| 2035 | 40.68 | 71.03 | 94.99 |
| 2040 | 26.31 | 60.69 | 93.86 |

- **High renewables (90% by 2040):** the price falls from £97.30 to about £26/MWh.
- **Moderate (70%):** about £61/MWh.
- **Low (50%):** it stays near the baseline, about £94/MWh.

**History.** The renewables share rose from 6.9% in 2010 to 46.4% in 2023. Prices stayed between about £37 and
£58/MWh up to 2020. They jumped to £127.47 in 2021 and £211.84 in 2022, during the gas price crisis, then fell to
£97.30 in 2023.

## ⚠️ Limitations

- The sensitivities (α) are assumed. They are not estimated from the data.
- Each scenario has its own α, so the gap between scenarios comes from both the renewables path and the sensitivity.
- Only the renewables share changes. Gas and carbon prices, demand and interconnection are held fixed.
- The 2023 baseline (£97.30/MWh) is still above the prices from before 2021.
- 2024 is not used: the projection starts in 2025 from the 2023 values.

## ⚙️ How to run

You need Python 3.8 or newer, with pandas, numpy, matplotlib and Jupyter. The notebook was last run on Python 3.12.

```bash
git clone https://github.com/Ahmad-MAA/Renewable_Energy_Impact.git
cd Renewable_Energy_Impact
pip install pandas numpy matplotlib notebook
jupyter notebook electricty_market.ipynb
```

The notebook reads `Electrcity_dataset.csv` from its own folder.

**Note on "Run All":** in section 6, the first cell stops with an `IndexError`, because 2024 has no renewables share.
Select the next cell, then choose **Run → Run Selected Cell and All Below**. The later cells set the baseline to 2023
and give the results above.
