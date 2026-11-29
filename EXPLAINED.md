# This project, explained simply

A plain-language guide to **Renewable_Energy_Impact**: what it is, the idea behind it, the problem it tackles, where it
is useful, what it found, and how to answer questions about it. No background in energy or maths is needed. The
technical version is in the [README](README.md).

---

## 1. The 5-year-old version

Imagine a lemonade stand that needs 10 cups of lemonade every hour. Lots of children want to sell to it:

- some have **free lemons from their garden**, so they can sell very cheaply;
- some have to **buy lemons from the shop**, so they must charge more.

The stand buys from the cheapest children first, until it has 10 cups. The **last child it needs** sets the price,
and everyone gets paid that price.

Now more children with free garden lemons turn up. The stand fills its 10 cups before it reaches the expensive
sellers, so the last seller needed is a cheaper one, and **the price goes down**.

Electricity works like this:

- Wind turbines and solar panels are the children with **free lemons**. Wind and sunshine cost nothing.
- Gas power stations are the ones who **buy lemons from the shop**. They pay for the gas they burn.

This project asks: **as Britain builds more wind and solar, how much could the price of electricity fall?**

---

## 2. Words you need, explained

| Word | What it means in everyday language |
|---|---|
| **Electricity generation** | Making electricity, in power stations, wind turbines, solar panels and so on. |
| **Renewable energy** | Energy from sources that don't run out: wind, sun, water, plants. |
| **Renewables' share** (the data calls it "penetration") | Out of all the electricity made in a year, the percentage that came from renewables. 46.4% means almost half. |
| **Wholesale price** | The price electricity companies pay to buy electricity in bulk, before it reaches your home. It is **not** your bill. Your bill also pays for the cables, the company's costs, government schemes and VAT. |
| **MWh (megawatt-hour)** | A unit of electricity: 1,000 kWh. A typical UK home uses about 2,700 kWh a year, so 1 MWh is roughly **4 to 5 months** of a home's electricity. |
| **kWh (kilowatt-hour)** | The "unit" on your electricity bill: for example, a 1,000-watt heater running for one hour. |
| **£/MWh** | Pounds per megawatt-hour. £97.30/MWh is the same as **9.73p per kWh**. |
| **GWh, TWh** | Bigger units. 1 GWh = 1,000 MWh. 1 TWh = 1,000 GWh. The UK uses about 300 to 390 TWh a year. |
| **Marginal cost** | The extra cost of making one more unit. For wind and solar it is almost zero, because the fuel is free. For gas, it is mostly the gas. |
| **Merit order** | The queue of power stations, from cheapest to dearest to run. The grid uses them in that order. |
| **Merit-order effect** | More cheap renewables push the expensive stations out of the queue, so **the price falls**. This is the idea the project models. |
| **Baseline** | The starting point the future is measured from. Here: 2023, at £97.30/MWh and 46.4% renewables. |
| **Scenario** | A "what if" story about the future. It is not a prediction. This project has three: High, Moderate and Low renewables growth. |
| **Sensitivity (α, "alpha")** | How strongly the price reacts to more renewables. A bigger α means each extra bit of renewables cuts the price more. |
| **Exponential decay** | Falling by the same **percentage** each step, not the same amount. Each fall is smaller in pounds than the one before, because it is a slice of a smaller price. |
| **Projection** | Working out what *would* happen *if* the scenario's assumptions were true. |
| **Gas price crisis (2021–22)** | Gas prices across Europe shot up after the pandemic and Russia's invasion of Ukraine. Gas stations set the price most of the time, so electricity prices shot up too. |
| **DESNZ** | The UK government's Department for Energy Security and Net Zero, which publishes the statistics this project uses. |

---

## 3. The problem this project tackles

**The question:** if Britain keeps building wind and solar, what could happen to wholesale electricity prices up to
2040?

**Why it matters:**

- **Households and businesses:** wholesale prices feed into energy bills.
- **Government:** it helps decide how fast to build renewables, and whether they pay for themselves.
- **Energy companies and investors:** they need to know what electricity might sell for in future.

**The difficulty:** prices depend on many things at once: gas prices, demand, the weather, imports, carbon taxes. So
the project isolates **one** effect, more renewables, and asks what it alone could do to the price.

---

## 4. How the project works, step by step

1. **Collect the data.** Yearly figures for 2010 to 2024 from UK government energy statistics: renewables' share,
   average wholesale price, demand and installed renewable capacity.
2. **Clean it.** 2024 has a price but no renewables share yet, so it is left out. That leaves 14 complete years,
   2010 to 2023.
3. **Look at history.** Plot both measures over time to see what happened.
4. **Pick the starting point.** 2023 is the latest complete year: **£97.30/MWh** with **46.4%** renewables.
5. **Write three "what if" stories** for 2025 to 2040. In each, renewables' share climbs in a straight line from 46.4%
   to a target:

   | Scenario | Renewables in 2040 | Growth per year | Price cut per extra 1% of renewables |
   |---|---|---|---|
   | High | 90% | +2.9 points | about 3% |
   | Moderate | 70% | +1.6 points | about 2% |
   | Low | 50% | +0.2 points | about 1% |

6. **Apply one rule to turn renewables into a price:**

   ```
   price = £97.30 × e^(−α × (renewables share − 46.4))
   ```

   In words: **every extra percentage point of renewables takes a fixed slice off the price**. The slice is about 3%
   in High, 2% in Moderate and 1% in Low. ("e" is the number 2.718…, which makes "the same percentage each step" work
   neatly.)

**A worked example** (the High scenario in 2030):

- Renewables have climbed for 5 years at 2.9 points a year, from 46.4% to **60.9%**: 14.5 points more.
- α is 0.03, so the price is multiplied by e^(−0.03 × 14.5) = e^(−0.436) ≈ **0.647**.
- £97.30 × 0.647 ≈ **£62.92/MWh**, which is the value the notebook gives.

---

## 5. What it found

### What happened from 2010 to 2023

![Renewables' share, 2010–2023](charts/history_renewables.png)

- Renewables grew from **6.9%** to **46.4%** of Britain's electricity.

![Wholesale prices, 2010–2023](charts/history_prices.png)

- Until 2020, prices stayed between about **£37 and £58/MWh**.
- Then the **gas crisis** hit: **£127.47** in 2021, **£211.84** in 2022, back to **£97.30** in 2023.

**What this tells us:** gas prices, not renewables, caused the biggest swings. So the history alone can't measure how
much renewables lower prices. That is why the model's sensitivities are assumptions, and the project says so openly.

### The three futures

![Scenarios](charts/scenario_renewables.png)

![Projected prices](charts/price_projections.png)

In both charts, **blue** is High, **orange** is Moderate and **green** is Low.

| Scenario | 2030 | 2035 | 2040 | Change from £97.30 | Per kWh in 2040 |
|---|---|---|---|---|---|
| High (90% renewables) | £62.92 | £40.68 | **£26.31** | −73% | 2.6p |
| Moderate (70%) | £83.13 | £71.03 | **£60.69** | −38% | 6.1p |
| Low (50%) | £96.14 | £94.99 | **£93.86** | −3.5% | 9.4p |

In plain words:

- **More renewables, lower prices.** In the High story, wholesale electricity in 2040 costs about a quarter of 2023's
  price.
- **The biggest falls come first.** The same percentage cut on a smaller price is fewer pounds. In the High story the
  price falls £34 from 2025 to 2030, but only about £14 from 2035 to 2040.
- **If renewables stall, so do prices.** In the Low story the price hardly moves.

---

## 6. Where this kind of work is useful

- **Energy policy:** estimating what building renewables could do for prices, as part of a wider case.
- **Electricity suppliers and traders:** a simple, explainable view of long-term prices, to plan contracts.
- **Investors:** a quick check of whether future prices could support a wind or solar farm. Lower prices are good for
  bill payers, but they also mean each new farm earns less.
- **Consumer groups and journalists:** explaining the merit-order effect with real UK numbers.
- **Teaching:** a clear, small example of turning public data into scenarios, in Python.

It also shows a data workflow from start to end: load real data, clean it, check it, visualise it, model it and
explain it.

---

## 7. What the model does **not** do (be honest about this)

- **The sensitivities (α) are assumed, not measured.** They are reasonable-looking choices, not estimates from data.
- **Each scenario has its own α.** So part of the gap between the futures comes from the assumption, not only from
  how many renewables are built. If High used Moderate's α, its 2040 price would be **£40.68**, not £26.31.
- **Only renewables change.** Gas prices, carbon prices, demand and imports are frozen at 2023's level.
- **2023 was still an expensive year** after the gas crisis, so part of any fall is prices getting back to normal.
- **It works in yearly averages.** Real prices change every half hour, and are high when the wind is still.
- **It is a projection, not a forecast.** It says "if these assumptions hold, this follows", not "this will happen".

---

## 8. Defending the project: likely questions, and good answers

**"In one sentence, what does your project show?"**
> Using UK government data and a merit-order model, it shows how wholesale electricity prices could fall as
> renewables grow: to about £26/MWh by 2040 with 90% renewables, £61 with 70%, and £94 if growth stalls at 50%.

**"Why should more renewables make electricity cheaper?"**
> Wind and solar have almost no running cost, because their fuel is free. The grid uses the cheapest sources first,
> and the most expensive one still needed sets the price. More renewables means the expensive gas stations are needed
> less often, so the price-setting station is cheaper. That is the merit-order effect.

**"But prices went *up* in 2021 and 2022 while renewables were growing. Doesn't that disprove it?"**
> No. That rise came from the gas crisis: gas prices shot up, and gas stations still set the price most of the time.
> In fact, over 2010–2023 the price and renewables share move together (a correlation of +0.51) purely because of
> those crisis years. Before the crisis, 2010–2020, the link is weak and slightly negative (−0.20). That is exactly
> why I didn't estimate the effect from this data. I used stated assumptions instead, and said so.

**"Where do the α values come from?"**
> They are assumptions, chosen to represent weak, medium and strong price responses. That is a limitation. The next
> step would be to estimate α from the data while allowing for gas prices, for example with a regression on monthly
> or half-hourly data that includes the gas price.

**"Why does each scenario have a different α?"**
> That was a modelling choice: it treats faster renewables growth as also bringing a stronger price effect. A fair
> criticism is that the merit-order effect is a property of the market, not of the scenario. With one shared α, the
> scenarios would differ only by how much renewables are built. I have shown that difference in the README: High
> would end at £40.68 instead of £26.31 with Moderate's α.

**"Why an exponential curve and not a straight line?"**
> A straight line would eventually push prices below zero, which makes no sense over a whole year. An exponential
> curve takes the same percentage off each step, so the price falls quickly at first, then levels off and never goes
> negative. That matches the idea that the first renewables displace the most expensive stations.

**"Why start from 2023 and not 2024?"**
> 2023 is the latest year with both a price and a renewables share in the dataset. 2024 only has its price
> (£73.41/MWh). The model needs both numbers for its starting point.

**"Does this mean my electricity bill will drop by 73%?"**
> No. This is the **wholesale** price, which is only one part of a bill. Bills also pay for the networks, suppliers'
> costs, government schemes and VAT. And it is a scenario, not a forecast.

**"Is the data trustworthy?"**
> It comes from UK government energy statistics (DESNZ). One unit was labelled wrongly in the original file: demand
> was marked as MWh but is really GWh (316,800 GWh is 316.8 TWh, the UK's 2023 demand). The label has been corrected,
> and no values changed.

**"How do you know the numbers in your report are right?"**
> The notebook's code was re-run from top to bottom, and every figure in the README matches its output. The charts
> are drawn by a separate script, `make_charts.py`, using the same data, starting point and formula. It prints the
> 2025, 2030, 2035 and 2040 prices, so anyone can compare them.

**"Did you have any help?"**
> Answer this honestly, in your own words. For example: the analysis and modelling choices are mine. I used an AI
> coding assistant (Claude Code) to check the README against the notebook, fix the unit label, draw the charts and
> write these explanations. I reviewed and merged each change myself.

**"What would you do next?"**
> 1. Estimate α from data, allowing for gas and carbon prices.
> 2. Use one shared α for all scenarios.
> 3. Add 2024 and 2025 (renewables reached about 50% of UK generation in 2024).
> 4. Use half-hourly prices, to capture windy and still days.
> 5. Add gas-price scenarios, because they still drive prices.

---

## 9. The whole project in one paragraph

Wind and solar have free fuel, so when there is more of them, the grid needs fewer expensive gas stations and
the price falls. This is the merit-order effect. Using UK government data for 2010–2023, the project shows renewables
rising from 6.9% to 46.4% of electricity, while prices were driven mostly by gas, especially in the 2021–22 crisis.
Starting from 2023's £97.30/MWh, it projects three futures to 2040: about **£26** with 90% renewables, **£61** with
70%, and **£94** with 50%. The model is deliberately simple. Its price sensitivities are assumptions, and only
renewables change. It is a clear "what if" tool, not a forecast, and the project is open about what it leaves out.
