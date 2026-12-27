# Hedging an equity portfolio with put options

This research note investigates to what extent strategically holding, monetising and reinvesting the proceeds from put options against SPY, an S&P 500 ETF, reliably improves risk-adjusted performance against holding SPY alone across market environments. In contrast to diversifiers, which can suddenly become strongly positively correlated with market beta during periods of stress, puts can be more dependable as a hedge because they are negatively correlated by design. Moreover, puts can often be purchased at relatively low premiums during calmer market environments before being monetised at particularly high multiples during downturns, providing cash to build market exposure at depressed prices ahead of a recovery.

I find that an optimal trading strategy leaning on these principles outperforms SPY on select metrics of risk-adjusted returns (including the ratio of relative ending equity to relative maximum drawdown) over most one-year periods between 2006 and 2026. Over 237 such periods, one starting each month, the strategy scored above SPY on this ratio in 196 (83%) and had a smaller maximum drawdown in 207 (87%), at a median cost of 1.7 percentage points of return.

> **Main limitations:** the size of the benefit depends on how long before a fall the put was bought, on how expensive volatility was at purchase, and on a few extreme days. The sample is also small, as the 237 one-year periods used to choose the hedge overlap, and amount to only approximately 19 separate years. Put prices are modelled. This is therefore a research result and not a strategy ready to trade.

## Read the research

The [full report](https://danielhalm1407.github.io/equity-put-hedging/) sets out the results, with interactive figures. The appendices hold the detail behind it.

- [Appendix A: Testing option price dynamics over recent drawdowns](https://danielhalm1407.github.io/equity-put-hedging/probing/)
- [Appendix A.2: Comparing modelled put prices with listed puts on SPY, QQQ and SMH](https://danielhalm1407.github.io/equity-put-hedging/listed-put-prices/)
- [Appendix B: Option hedge structures compared over the GFC](https://danielhalm1407.github.io/equity-put-hedging/validation/)
- [Appendix C: Optimising put option moneyness for drawdown-adjusted returns](https://danielhalm1407.github.io/equity-put-hedging/optimisation/)
- [Appendix D: Making the put hedge affordable](https://danielhalm1407.github.io/equity-put-hedging/selling-rules/), with [every trade in Appendix D.1](https://danielhalm1407.github.io/equity-put-hedging/selling-rules-trades/)
- [Appendix D.2: Stepping down to a lower strike](https://danielhalm1407.github.io/equity-put-hedging/step-down/)

## Rebuild the pages

Python 3.11 or later is required. Every page is built from the data saved in this repository, with no account or network connection.

```bash
pip install -e ".[test]"
python -m pipelines.put_hedging_report                                         # the main report
python -m pipelines.option_probe_figures                                       # Appendix A
python -m pipelines.listed_put_prices_report                                   # Appendix A.2
python -m research.put_option_hedging.option_hedge_structures_probe --publish  # Appendix B
python -m pipelines.option_grid_sweep --publish-only                           # Appendix C
python -m pipelines.put_hedging_v2_report                                      # Appendices D and D.1
python -m pipelines.put_hedging_steps_report                                   # Appendix D.2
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
