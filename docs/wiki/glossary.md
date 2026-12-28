# Trading and project glossary

[Wiki home](README.md) · [Setup](setup.md) · [Prices](prices.md) · [Trade receipt](trade.md) · [Decisions](decisions.md) · [Backtesting](testing.md)

Press **Ctrl+F** to find a word. Examples refer to our virtual EUR/USD wallet.

| Term | Plain meaning |
|---|---|
| .gitignore | Rules telling Git which untracked files to leave out, such as local datasets. |
| Ablation test | Remove one input and repeat the experiment to see what changes. |
| Ablation | Repeat a test with one piece removed to see what changes. |
| Allocation cap | Maximum share of account value permitted for a purchase. |
| Allocation | Share of the account invested in an asset. |
| Amount invested / spend | Dollars committed at purchase, including the effect of the buy cost. |
| Arithmetic mean | Sum of the observations divided by their count. |
| Assertion | A statement of what must be true. A failed assertion fails the test. |
| Asset | Something of value you own, such as euros. |
| Audit trail | Records that let another reader trace a claim from prices through trades to the final balance. |
| Average win / loss | Mean dollar gain among winners or mean dollar loss among losers, calculated separately. |
| Backtest | Replay past prices to see what a set of rules would have done. |
| Balance | An amount held in an account. Check whether a report means cash or total equity. |
| Base currency | First currency in a pair. Here it is EUR. |
| Baseline | The original setup or strategy used for comparison after a change. |
| Basis point (bp) | One hundredth of a percentage point. 100 bps equal 1%. |
| Bearish / bullish | Expecting a price to fall / rise. |
| Benchmark | A reference for comparison, such as buying once and holding. |
| Binding constraint | The limit that gives the smallest permitted investment. |
| Breakeven | A completed trade with zero net gain or loss after costs. |
| Budget breach | A realized loss larger than the planned allowance. |
| BUY | Exchange some USD for EUR. |
| Byte-for-byte match | Two files contain exactly the same sequence of bytes, including formatting. |
| Capital | Money available to start or run the strategy. |
| Cash | Dollars currently held in our wallet. |
| Checksum | File fingerprint used to detect a change. |
| Class / object | A class is a blueprint. An object is one instance, such as a fresh wallet with its own balance. |
| Clean environment | Fresh Python environment with only the required project packages installed. |
| CLI | Command-line interface. You choose an action by typing a command and options. |
| Configuration / TOML | Settings stored separately from code. TOML groups named values into sections. |
| CSV | A table stored as text with comma-separated columns. |
| Cumulative return | Total percentage change over the whole run, without converting to a yearly rate. |
| Data leakage | Using information that should have been unavailable, such as tomorrow's rate in today's decision. |
| Data pipeline | The ordered steps that take downloaded files to tables we can use. |
| Data provenance | The record of where data came from and how it was prepared. |
| Dataclass | A Python record with named fields. Our frozen records prevent changing fields after creation. |
| Dataset / schema | A collection of rows and the rules for their columns, such as a date and a positive number. |
| Decision date | When a signal is generated. Cash has yet to move. |
| Decision engine | Rules that turn factor votes and current holdings into one suggested action. |
| Default | The choice used when you give no override. Our default split is development. |
| Development data | The 770 observations from 2021–2023 used to build and debug the rules. |
| Downside concentration | Largest single loss divided by the sum of loss sizes in the window. No losses gives zero here. |
| Drawdown halt | A rule that blocks new entries for the rest of this run after a large decline from the peak. |
| Drawdown | Percentage decline from the highest account value reached so far. |
| Duplicate / conflict | Repeated dates with the same rate are counted and removed. Different rates on one date stop processing. |
| ECB | European Central Bank, the publisher of our exchange rates. |
| Effective rate | Conversion rate after the simulated spread and slippage. |
| Entry / exit | Opening / closing a position. |
| Equal weighting | Each factor contributes one vote at most. |
| Equity curve | A line showing the changing value of the account over time. |
| Equity | Cash plus the current dollar value of euros held. |
| EUR/USD | US dollars per euro. A rising number means each euro buys more dollars. |
| Exception / ValueError | An error that interrupts normal processing. ValueError flags an unacceptable value. |
| Excess loss | The part of a realized loss beyond the risk budget. Losing $80 on a $50 budget gives $30 excess. |
| Execution date | When the exchange actually happens in the simulation. |
| Experiment log / AI log | One records trials and outcomes. The other records AI assistance, checks and corrections. |
| Exposure | How much of the account is affected by a market move. |
| Factor | One measurable condition used in a decision. |
| Feature | A measured input, such as the recent percentage price change. |
| Fill | A completed order execution with a price and quantity. A full trade here has two fills. |
| Finite number | A real numeric value excluding infinity and NaN, which means not a number. |
| Flat | Holding no euros. A flat price instead means the quote stayed unchanged. |
| Forex (FX) | Exchanging currencies. |
| Fractional units | Parts of a euro. Keeping the full calculated quantity avoids rounding each intermediate step. |
| Freeze | Record exact settings, code and intended comparisons before opening the final results. |
| Gap risk | Risk of the next available price jumping past a planned exit level. |
| Git | Tool that records versions of project files. A commit is a saved set of changes. |
| Gross profit | Gain before costs on the quantity actually traded. |
| Historical data | Past observations recorded on their original dates. |
| HOLD | Keep the euros already owned. |
| Holdings | Assets currently owned. Our EUR holdings are measured in euros. |
| Holdout / final test | The 255 observations from 2025 reserved for the final evaluation. |
| Holdout evaluation | Testing fixed rules on a period whose outcomes were kept out of design decisions. |
| In memory | Stored by the running program. The wallet history disappears when it ends unless exported. |
| Index | A row label. Our loader uses the date to identify each observation. |
| Integration test | A check that components work together, such as rebuilding files and reading them through the loader. |
| JSON | A text format for named values and lists, used for the manifest. |
| Lag | Distance back in observations. A lag of ten skips back ten published prices. |
| Ledger | Record of transactions and balances. |
| Leverage | Taking exposure larger than your own capital would normally allow. Our wallet uses no borrowing. |
| Library / dependency | Reusable code. A library the project relies on is a dependency. |
| Liquidation | Selling the entire position and converting it to cash. |
| Long position | Owning euros so a rising EUR/USD increases their dollar value. |
| Lookback | Number of past observations used in a calculation. |
| Machine learning (ML) | Learning relationships from examples. Panchatantra uses fixed rules throughout and does not train a model. |
| Manifest | File describing the dataset, its source, dates, counts and fingerprints. |
| Mark to market | Update equity using the latest reference price even if no trade occurs. |
| Matplotlib | A library for drawing charts, installed for later reports. |
| Median | Middle value after sorting. For an even count average the two middle values. |
| Method | An action attached to an object. wallet.buy requests a purchase and wallet.observe processes a new price. |
| Missing value / gap | A blank price is missing. A gap is time between rows. Scheduled holidays can explain a gap. |
| Module / package | A module is typically one Python file. A package groups modules under one name. |
| Momentum | Recent movement in price. Our vote checks whether it rose over ten observations. |
| Moving average | Mean recalculated each time a new observation replaces the oldest one. |
| Net profit / P&L | Profit or loss after costs. A negative amount means a loss. |
| NumPy | A library for working with arrays of numbers. |
| Observation | One published price on one date. |
| Open position / closed position | We hold euros after buying. Selling all of them closes the position. |
| Order side | BUY spends dollars. SELL converts all held euros back to dollars. |
| Order | Instruction to buy or sell. A pending order is waiting for execution. |
| Out-of-sample return | The result for a period not used to design the strategy. |
| Override | A higher priority rule changes the action suggested by the votes. |
| Pandas / DataFrame | Pandas works with tables. A DataFrame is its spreadsheet-like table of rows and columns. |
| Parameter / threshold | A parameter is an adjustable setting. A threshold is a cutoff such as the 80% entry vote. |
| Partition / split | A separate slice of history assigned a specific purpose. |
| Passive allocation | Buy a fixed starting share of the account once and hold it until the scheduled sale. |
| Peak equity | Highest observed account value so far, including starting money. |
| Pending order | A request waiting for the next supplied price. Only one can wait at a time. |
| Percentage point | The difference between percentages. Going from 2% to 5% is a rise of three percentage points. |
| pip | Python's package installer. The command pip check checks installed dependency compatibility. |
| Population standard deviation | Square root of the mean squared distance from the mean. It measures how spread out the values are. |
| Portfolio | Everything the account owns, including cash. |
| Position sizing | Deciding how much to spend on a trade. |
| Preprocessing / normalization | Prepare data consistently. Here we parse dates, read numbers and sort oldest first. |
| Proceeds | Money received from selling, including the amount recovered from the investment. |
| Publication calendar | Dates when ECB quotes are expected. TARGET holidays are scheduled closures excluded from our checks. |
| Pullback | A move against a broader trend that may be temporary. |
| pytest | The tool that discovers and runs our automated tests. |
| Python interpreter | The program that runs Python instructions. |
| Quote currency | Currency used to express the price. Here it is USD. |
| Raw / processed data | Raw files preserve the download. Processed files contain the selected, checked rows. |
| README / Markdown | The README is the starting guide. Markdown is the plain-text format used for these .md pages. |
| Realized / unrealized | A gain or loss locked in by selling / still changing while held. |
| Reconciliation | Checking that different ways of computing the same balance agree. |
| Reference rate | Published benchmark used before our simulated costs. |
| Rehearsal | Practice setup, demonstration and a small change before the final evaluation. |
| Repository (repo) | The project folder and its tracked history. The root is its top folder. |
| Reproducibility | Getting the same output again with the same input, settings and code. |
| Return | Gain or loss divided by the starting value, usually shown as a percentage. |
| Risk budget | Planned loss allowance for a trade. Actual losses can exceed it. |
| Rolling window | A fixed number of recent observations that moves forward with each new row. |
| Round trip | One purchase followed by a sale. Both sides incur costs. |
| Sample size | Number of examples behind a result. The 2024 win rate uses nine trades. |
| Scheduled exit | A sale planned in advance to finish a simulation with no open position. |
| Score | Count of passing votes. Four out of five is not a probability of profit. |
| Selection bias | Choosing a result because it looked best in a set of trials can make expected performance look too high. |
| SELL | Exchange all held euros back into dollars. |
| Sensitivity analysis | Change an assumption, such as trading cost or vote cutoff, and check how results change. |
| SHA-256 | The method used to produce the recorded file fingerprints. |
| Short selling | Selling borrowed assets in anticipation of a fall. Our wallet cannot sell euros it does not own. |
| Signal date / fill date | The day an order was requested and the later day money changed hands. |
| Signal | A decision generated by the rules. |
| Simple return | New price divided by previous price minus one. Multiply by 100 to express it as a percentage. |
| Slippage | Difference between expected and actual execution prices. Our simulation assumes a small adverse change. |
| Smoke test | A quick check that the program starts and performs a basic task. |
| Snapshot | Saved copy of the exact code, settings, data and results needed to repeat a run. |
| Spread | Gap between buy and sell quotes. Our simulation uses a fixed allowance per exchange. |
| Square root | A number that multiplied by itself gives the original value. The positive square root of 16 is 4. |
| STAY OUT | Keep cash when no position is open. |
| Stop price | The reference level that triggers a sell request. The fill can be higher or lower. |
| Stop-loss | A condition that triggers an exit request. The eventual price can differ. |
| Stress test | Repeat an example under tougher assumptions. We test doubling costs from 3 to 6 basis points per side. |
| Synthetic data / fixture | Synthetic prices are invented. A fixture supplies a repeatable starting point for a test. |
| Target gap | Actual return minus the target, expressed in percentage points. |
| Terminal / PowerShell | The terminal is the window for commands. PowerShell interprets what you type. |
| Time invested | Fraction of recorded dates on which the wallet held any euros. |
| Time series | Observations in chronological order. Changing their order changes what counts as the past. |
| Trade ID | Number connecting the entry and exit of one trade within a run. |
| Transaction costs | Direct conversion costs embedded in the buy and sell prices. The displayed total is informational. |
| Trend | General direction of prices over a period. |
| Trial configuration | Separate settings file used to test a change while keeping the original intact. |
| Trough | Low point following a peak. Their difference measures the decline. |
| Unavailable | Too little history to calculate a full score. No signal is issued. |
| Unit test | A focused check of one small behavior, such as rejecting a negative cost. |
| Units | Quantity held. In this project one unit is one euro. |
| UTC | A common time standard for comparing timestamps across countries. |
| Validation (settings) | Checking inputs before using them. For example, exit votes must be below entry votes. |
| Validation data | The 256 observations from 2024 reserved for checking the developed strategy. |
| Validation run | Replay the same rules on a separate period to see which findings repeat. |
| Variance | Average squared distance from the mean when describing the entire window. |
| Variant | A version of an experiment with a specified change to the original setup. |
| Version pinning | Recording exact library versions in requirements.txt so others can install the same versions. |
| Virtual environment (.venv) | A separate place for this project's Python tools and libraries. |
| Virtual wallet | A simulated account that stores USD cash and EUR holdings without moving real money. |
| Volatility | How much returns fluctuate over time. |
| Vote | One yes or no comparison. A pass earns one point, a fail earns zero. |
| Warm-up | Earlier prices used to calculate the first indicators before trading starts. |
| Win rate | Profitable closed trades divided by all closed trades. |
| XML | A text format with named tags. The second ECB export helps cross-check the CSV. |
| ZIP archive | A compressed container. Our ZIP holds a CSV with many currencies. |
