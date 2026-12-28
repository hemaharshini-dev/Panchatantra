# Phase 2 · Read every line of Trade 1

[Previous phase](prices.md) · [Wiki home](README.md) · [Glossary](glossary.md) · [Phase 3](decisions.md)

Start with **$10,000 and no euros**. This is the rising-price example from our [wallet demo](../../panchatantra/portfolio.py). We chose the prices and order dates by hand to check the arithmetic.

## The receipt

| Field | Example | What it means |
|---|---|---|
| Trade ID | 1 | A number linking this purchase to its eventual sale within one wallet run |
| Buy decision date | Thursday, Jan 7 | We request a purchase. The wallet still holds $10,000 |
| Buy execution date | Friday, Jan 8 | The next supplied price arrives and the purchase happens |
| Buying reference rate | 1.10000 | The benchmark price in dollars per euro on Friday |
| Effective buying rate | 1.10033 | The price we pay per euro after simulated costs |
| Amount invested | $1,100 | The total dollars taken from cash for this purchase |
| Units purchased | €999.70009 | The euros received for those dollars |
| Sell decision date | Friday, Jan 8 | After buying, we request a sale. We still own the euros |
| Sell execution date | Monday, Jan 11 | The next observation arrives and we exchange all euros back |
| Selling reference rate | 1.20000 | Monday's benchmark in dollars per euro |
| Effective selling rate | 1.19964 | The dollars received per euro after simulated costs |
| Selling proceeds | $1,199.28 | Dollars returned by the sale, including the original investment |
| Transaction costs | $0.69 | Direct cost of both conversions, already included in the effective rates |
| Net profit | $99.28 | Proceeds minus the $1,100 we spent |
| Final balance | $10,099.28 | The $8,900 we kept plus the sale proceeds |

**Why two dates?** A decision creates a pending order. Execution, also called a fill, moves the money. Friday can be both the day Thursday's order fills and the day we place Monday's order. The wallet uses the next supplied observation. The dates here are in 2021 and the rates are invented.

## Follow the money

Our [settings](../../config.toml) assume two basis points for spread and one for slippage per exchange. One basis point is 0.01%. Three basis points equal 0.03%, written as 0.0003 in a calculation.

1. **Buy.** Pay slightly more per euro. 1.10 × 1.0003 = 1.10033. Divide $1,100 by 1.10033 to receive about €999.70009.
2. **Hold.** At the 1.10 benchmark, those euros are worth $1,099.67. Add $8,900 cash to get $9,999.67 of equity. The $0.33 drop comes from the buy cost.
3. **Sell.** Receive slightly less per euro. 1.20 × 0.9997 = 1.19964. Multiply the euros by 1.19964 to get $1,199.28.
4. **Check.** $1,199.28 − $1,100 = $99.28. The gain is now realized. We hold no euros.

## Why isn't the answer $100 minus $0.69?

Without costs, we could buy €1,000. We actually bought about €999.70. Only those euros earned the $0.10 rise per euro.

| Step | Dollars |
|---|---:|
| Gain on the actual euros before direct costs | +99.97 |
| Buy cost | −0.33 |
| Sell cost | −0.36 |
| **Net profit** | **99.28** |

The missing three cents are the gain we never earned on the roughly €0.30 we didn't buy. When calculating profit from actual proceeds, subtracting the costs again would count them twice. The wallet rounds numbers for display only.

## From receipt to code

Read the [wallet](../../panchatantra/portfolio.py) as a sequence. First observe Thursday's price, then queue a buy. Friday's observation fills it. Queue a sale on Friday and Monday's observation fills it. The caller supplies the dates in order. The wallet cannot detect an accidentally skipped publication day by itself.

| Term | Meaning here |
|---|---|
| Virtual wallet | A simulated account that stores USD cash and EUR holdings without moving real money. |
| Class / object | A class is a blueprint. An object is one instance, such as a fresh wallet with its own balance. |
| Method | An action attached to an object. wallet.buy requests a purchase and wallet.observe processes a new price. |
| Dataclass | A Python record with named fields. Our frozen records prevent changing fields after creation. |
| Pending order | A request waiting for the next supplied price. Only one can wait at a time. |
| Signal date / fill date | The day an order was requested and the later day money changed hands. |
| Order side | BUY spends dollars. SELL converts all held euros back to dollars. |
| Amount invested / spend | Dollars committed at purchase, including the effect of the buy cost. |
| Fractional units | Parts of a euro. Keeping the full calculated quantity avoids rounding each intermediate step. |
| Open position / closed position | We hold euros after buying. Selling all of them closes the position. |
| Long position | Owning euros so a rising EUR/USD increases their dollar value. |
| Short selling | Selling borrowed assets in anticipation of a fall. Our wallet cannot sell euros it does not own. |
| Transaction costs | Direct conversion costs embedded in the buy and sell prices. The displayed total is informational. |
| Round trip | One purchase followed by a sale. Both sides incur costs. |
| Mark to market | Update equity using the latest reference price even if no trade occurs. |
| Excess loss | The part of a realized loss beyond the risk budget. Losing $80 on a $50 budget gives $30 excess. |
| Stress test | Repeat an example under tougher assumptions. We test doubling costs from 3 to 6 basis points per side. |
| Synthetic data / fixture | Synthetic prices are invented. A fixture supplies a repeatable starting point for a test. |
| In memory | Stored by the running program. The wallet history disappears when it ends unless exported. |

The code stores an **Order** for the request, a **Fill** for the execution, a **Trade** for the paired entry and exit, and a **Balance** for each day's account value. The [wallet tests](../../tests/test_portfolio.py) check these records. A zero-cost test uses €1,000 at 1.10, then 1.20, so the expected gain is exactly $100 before costs.

## Try the demo

Run this from the project folder in PowerShell.

```powershell
.\.venv\Scripts\python.exe -m panchatantra --wallet-demo
```

<details><summary>Before running it · If the rate stays at 1.10, will we break even?</summary>

No. Both conversions still cost money. The $1,100 example ends with $9,999.34, a loss of $0.66. Each example starts with a fresh wallet.

</details>
