# Hedging an equity portfolio with put options

Does holding put options against SPY, the S&P 500 ETF, improve on holding SPY alone? I find that over most one-year periods between 2006 and 2026 it does, for a small cost in return. Of 237 such periods, one starting each month, the hedged portfolio had a smaller maximum drawdown than SPY in 207 (87%). The median drawdown was 9.8% against 12.1% for SPY, at a median cost of 1.7 percentage points of return.

The strategy is self-financing: each premium is paid by selling SPY, and nothing is borrowed. I buy three-month puts, sell them all once SPY falls 8% from its price at purchase, and use the proceeds to buy more SPY while it is cheaper. I then buy puts again either when a put expires or, after a sale, once implied volatility has fallen. The exact strike matters less, as strikes between 0.85× and 1.00× of the SPY price perform similarly, and I follow the 0.90× strike throughout.

> **Main limitations.** The size of the benefit depends on how long before a fall the put was bought, on how expensive volatility was at purchase, and on a few extreme days. The sample is also small: the 237 one-year periods used to choose the hedge overlap, and amount to only about 19 separate years. This is therefore a research result and not a strategy ready to trade.

## Read the research

The [full report](https://danielhalm1407.github.io/equity-put-hedging/) sets out the results, with interactive figures. The appendices hold the detail behind it.

- [Appendix A: Testing option price dynamics over recent drawdowns](https://danielhalm1407.github.io/equity-put-hedging/probing/)
- [Appendix B: Option hedge structures compared over the GFC](https://danielhalm1407.github.io/equity-put-hedging/validation/)
- [Appendix C: Optimising put option moneyness for drawdown-adjusted returns](https://danielhalm1407.github.io/equity-put-hedging/optimisation/)
- [Appendix D: Making the put hedge affordable](https://danielhalm1407.github.io/equity-put-hedging/selling-rules/), with [every trade in Appendix D.1](https://danielhalm1407.github.io/equity-put-hedging/selling-rules-trades/)

## Rebuild the pages

Python 3.11 or later is required. Every page is built from the data saved in this repository, with no account or network connection.

```bash
pip install -e ".[test]"
python -m pipelines.put_hedging_report                                         # the main report
python -m pipelines.option_probe_figures                                       # Appendix A
python -m research.put_option_hedging.option_hedge_structures_probe --publish  # Appendix B
python -m pipelines.option_grid_sweep --publish-only                           # Appendix C
python -m pipelines.put_hedging_v2_report                                      # Appendices D and D.1
python -m pytest -q
```

## Where things are

| Folder | Contents |
|---|---|
| `research/put_option_hedging/` | The text of each page, in Markdown, and the working scripts |
| `src/pipelines/` | The simulations, figures and page builder |
| `src/portutils/` | Option pricing, hedging rules, position accounting and scoring |
| `data/` | Daily prices, implied volatility and the saved results |
| `docs/` | The published pages |

Prices and implied volatility come from Interactive Brokers, with some prices from Yahoo Finance. This is research and not investment advice.
