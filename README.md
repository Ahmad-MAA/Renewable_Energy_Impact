# 📉 Impact of Renewable Energy on Wholesale Electricity Prices (Merit-Order Analysis)

This project looks at how a growing share of renewable electricity relates to wholesale electricity prices in Great
Britain. It then uses a simple **merit-order** model to project prices to 2040 under three scenarios.

> 📘 **New to the topic?** [EXPLAINED.md](EXPLAINED.md) explains the project in plain language: the idea, every term,
> the results, and answers to the questions people usually ask.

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
├── make_charts.py             # draws the charts below, with the notebook's model and plotting code
├── charts/                    # the charts used in this README
├── EXPLAINED.md               # the project in plain language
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
Each scenario has its own 2040 target and its own sensitivity α: see Results, section 2.

## 📈 Results

The charts are drawn with the notebook's own plotting code (see How to run).

### 1. What happened from 2010 to 2023

![Historical Renewable Penetration (2010–2023)](charts/history_renewables.png)

- **Renewables** rose in most years, from 6.9% in 2010 to 46.4% in 2023. The two small dips were in 2016 and 2021.

![Historical Wholesale Electricity Prices (2010–2023)](charts/history_prices.png)

- **Prices** stayed between about £37 and £58/MWh until 2020, while renewables kept growing.
- **Then gas prices surged.** The price jumped to £127.47 in 2021 and £211.84 in 2022, then fell back to £97.30 in 2023.

Gas prices, not renewables, drove the biggest moves in this period. So the history alone can't measure how much
renewables lower prices, and the model's sensitivities are assumptions (see Limitations).

### 2. The three scenarios

![Renewable Penetration Scenarios (2025–2040)](charts/scenario_renewables.png)

Every scenario starts from 2023's share (46.4%) in 2025 and rises in a straight line to its 2040 target:

| Scenario | Renewables share in 2040 | Growth per year | α (price sensitivity) | Each extra point of renewables… |
|---|---|---|---|---|
| 🔵 High | 90% | +2.9 points | 0.03 | cuts the price by about 3% |
| 🟠 Moderate | 70% | +1.6 points | 0.02 | cuts the price by about 2% |
| 🟢 Low | 50% | +0.2 points | 0.01 | cuts the price by about 1% |

### 3. What the model projects

![Projected Wholesale Electricity Prices (2025–2040)](charts/price_projections.png)

| Year | High (£/MWh) | Moderate (£/MWh) | Low (£/MWh) |
|---|---|---|---|
| 2025 | 97.30 | 97.30 | 97.30 |
| 2030 | 62.92 | 83.13 | 96.14 |
| 2035 | 40.68 | 71.03 | 94.99 |
| 2040 | 26.31 | 60.69 | 93.86 |

- **High renewables (blue line).** Renewables grow fastest, and each point has the strongest effect, so the
  price falls about 8% a year. The curve is steep at first and then flattens. A fixed share of a smaller price is fewer
  pounds: it falls £34.38 from 2025 to 2030, but only £14.37 from 2035 to 2040. By 2040 it reaches **£26.31/MWh, 73%
  below the baseline**.
- **Moderate (orange line).** The price falls about 3% a year, almost in a straight line: £83.13 in 2030 and
  £71.03 in 2035. By 2040 it reaches **£60.69/MWh, about 38% below the baseline**.
- **Low (green line).** Renewables barely grow (from 46.4% to 50%), so the price stays close to its starting
  £97.30 all the way. By 2040 it reaches **£93.86/MWh, only 3.5% below**.

**Reading the charts together.** The gap between the lines comes from two things: how far renewables grow (chart 2),
and how strongly each scenario says prices respond (α). Both are largest in the High scenario. If High used Moderate's
α of 0.02, its 2040 price would be £40.68, not £26.31. If Moderate used High's α of 0.03, its 2040 price would be
£47.93, not £60.69.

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

To redraw the charts in `charts/`, run `python make_charts.py` from the same folder. It uses the notebook's data,
baseline, scenarios, formula and plotting code. It prints the 2025, 2030, 2035 and 2040 prices so you can compare them
with the notebook. The history charts' titles give the years actually plotted (2010–2023); the notebook's own titles
say 2011–2024.

**Note on "Run All":** in section 6, the first cell stops with an `IndexError`, because 2024 has no renewables share.
Select the next cell, then choose **Run → Run Selected Cell and All Below**. The later cells set the baseline to 2023
and give the results above.
