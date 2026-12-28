# Phase 1 · How to read a currency price

[Previous phase](setup.md) · [Wiki home](README.md) · [Glossary](glossary.md) · [Next phase](trade.md)

**EUR/USD = 1.10** means one euro costs 1.10 US dollars. The first currency, EUR, is the **base currency**. The second, USD, is the **quote currency**. Read it aloud as “1.10 dollars per euro.”

| You have | You want | Calculation before costs |
|---|---|---|
| $110 | Euros | Divide by 1.10 to get €100 |
| €100 | Dollars | Multiply by 1.10 to get $110 |

If EUR/USD rises to 1.20, the same €100 is now worth $120. You still own exactly €100. Its value in dollars has changed. If you kept the original $110 in dollars, the rate change alone would leave you with $110.

## Reading our data

One row in [development.csv](../../data/processed/development.csv) is `2021-01-04,1.2296`. On January 4, 2021, the reference value of €100 was $122.96. The [ECB](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) publishes these daily benchmarks. They do not tell us the highest price that day or the exact deal a bank would offer.

An **observation** is one published row. Friday and Monday can be consecutive observations. We leave weekends and other unpublished dates empty. Inventing identical weekend prices would make the market look artificially calm.

## What is ecb-manifest.json?

Think of a book and its catalogue card. The CSV contains the prices. The [manifest](../ecb-manifest.json) describes the files. That descriptive information is called **metadata**.

| Field | How to read it |
|---|---|
| units | Which currency the numbers represent |
| sources, url | Where the files came from |
| download_file_mtime_utc | Saved file modification time in UTC |
| duplicates_removed | How many repeated observations were removed |
| first, last, rows, by_year | Date range and number of observations |
| sha256 | A file fingerprint used to detect changes |
| prior_prices_required | How many earlier observations the formulas need |

The loader compares each selected CSV with its local record in `data/processed/manifest.json`. The documentation copy preserves the original snapshot for comparison. A matching fingerprint shows that the file matches the recorded version. It cannot establish that the original price was correct.

## From download to usable prices

[The loader](../../panchatantra/data.py) reads the ECB exports, selects USD per EUR, checks dates and prices, and saves four separate tables. Both formats come from the same publisher. Matching values confirm consistency between files. We also check expected publication days.

| Term | Meaning here |
|---|---|
| Historical data | Past observations recorded on their original dates. |
| Dataset / schema | A collection of rows and the rules for their columns, such as a date and a positive number. |
| Raw / processed data | Raw files preserve the download. Processed files contain the selected, checked rows. |
| ZIP archive | A compressed container. Our ZIP holds a CSV with many currencies. |
| XML | A text format with named tags. The second ECB export helps cross-check the CSV. |
| Data pipeline | The ordered steps that take downloaded files to tables we can use. |
| Preprocessing / normalization | Prepare data consistently. Here we parse dates, read numbers and sort oldest first. |
| Time series | Observations in chronological order. Changing their order changes what counts as the past. |
| Index | A row label. Our loader uses the date to identify each observation. |
| Missing value / gap | A blank price is missing. A gap is time between rows. Scheduled holidays can explain a gap. |
| Duplicate / conflict | Repeated dates with the same rate are counted and removed. Different rates on one date stop processing. |
| Finite number | A real numeric value excluding infinity and NaN, which means not a number. |
| Publication calendar | Dates when ECB quotes are expected. TARGET holidays are scheduled closures excluded from our checks. |
| Data provenance | The record of where data came from and how it was prepared. |
| UTC | A common time standard for comparing timestamps across countries. |
| SHA-256 | The method used to produce the recorded file fingerprints. |
| Partition / split | A separate slice of history assigned a specific purpose. |
| Development data | The 770 observations from 2021–2023 used to build and debug the rules. |
| Validation data | The 256 observations from 2024 reserved for checking the developed strategy. |
| Holdout / final test | The 255 observations from 2025 reserved for the final evaluation. |
| Data leakage | Using information that should have been unavailable, such as tomorrow's rate in today's decision. |
| Reproducibility | Getting the same output again with the same input, settings and code. |

## Why 770 plus 65?

The warm-up file contains 131 observations from July–December 2020. The longest calculation needs five price changes today plus 60 earlier five-change calculations. They overlap, so we need 65 changes, which require 66 prices including today. The loader brings forward only the last 65 earlier prices.

Run `.\.venv\Scripts\python.exe -m panchatantra --check-data`. The development table in memory contains 835 rows. The flag `is_evaluation` is false on 65 background rows and true on 770 eligible rows. A flag is a yes/no value. Counting all 835 as trading days would be a mistake. See the [data tests](../../tests/test_data.py).

<details><summary>Try it · At 1.25, how many euros does $250 buy before costs?</summary>

$250 ÷ 1.25 = €200. Check by multiplying €200 by 1.25 to recover $250.

</details>
