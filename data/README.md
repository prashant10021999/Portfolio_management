# Indian market snapshot

The equity files use the Yahoo Finance chart endpoint for NSE-listed `.NS` instruments. The benchmark and factor files use Yahoo chart series for Indian indices. The supplied files are a frozen extract ending 31 December 2025. Dates are local market dates in Asia/Kolkata. The common equity sample starts on 1 February 2011. The equity panels retain a session only when the chosen basket has a positive, non-missing adjusted close for every constituent. Stock columns use the NSE ticker without the vendor’s exchange suffix.

| File | Coverage and construction |
|---|---|
| `nse_core_adjusted.csv` | 20 NSE equities, 3,659 sessions, Yahoo adjusted close in INR |
| `nse_wide_adjusted.csv` | 46 NSE equities, 3,659 sessions, Yahoo adjusted close in INR |
| `nse_turnover_inr.csv` | Core equities on the same dates. Yahoo Close multiplied by reported share volume. This is a turnover proxy. |
| `nifty50.csv` | NIFTY 50 daily price-index close (`^NSEI`), 3,659 sessions |
| `nse_factor_indices.csv` | NIFTY Midcap 50 (`^NSEMDCP50`), Bank (`^NSEBANK`), IT (`^CNXIT`), FMCG (`^CNXFMCG`), and Pharma (`^CNXPHARMA`), 3,621 complete sessions |
| `india_vix.csv` | India VIX daily levels (`^INDIAVIX`), 3,643 observations |

Source examples: [Infosys historical data](https://finance.yahoo.com/quote/INFY.NS/history/), [NIFTY 50 historical data](https://finance.yahoo.com/quote/%5ENSEI/history/), and [India VIX historical data](https://finance.yahoo.com/quote/%5EINDIAVIX/history/). Method and package references: [skfolio datasets](https://skfolio.org/user_guide/datasets.html) and [skfolio API](https://skfolio.org/api.html).

## Interpreting the classroom data

- The baskets are fixed and selected for available history. Applying them throughout the sample introduces survivorship and selection bias. They are teaching universes with limited historical coverage of additions and exits.
- Equity adjusted prices and benchmark price-index levels have different dividend treatment. Tracking error illustrates the method under this basis difference. A formal comparison would align total-return conventions.
- Sector and size indices serve as observable exposures in the time-series factor lessons. The characteristic, factor-constrained, and alpha-neutral lessons require a simulated point-in-time panel, placed on actual NSE dates.
- The volatility proxy uses lagged 60-session annualized stock volatility and scales it by lagged India VIX relative to its trailing median. India VIX provides a market-level signal. The exercise illustrates `implied_vol` metadata routing. It cannot validate stock-level options forecasts.
- The graph links, listing masks, expiry/default scenarios, transaction costs, management fees, and analyst views are teaching assumptions. Copula outputs include model-generated scenarios.
