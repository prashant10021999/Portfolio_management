"""Read the frozen Indian market inputs used in the classroom notebooks."""

from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
ASSETS = Path(__file__).resolve().parents[1] / "assets"


def _read(name):
    """Load a fresh date-indexed frame so notebook edits stay local."""
    return pd.read_csv(DATA / f"{name}.csv", index_col="Date", parse_dates=["Date"])


def load_nse_core_prices():
    """Adjusted daily closes in INR for the 20-stock classroom basket."""
    return _read("nse_core_adjusted")


def load_nse_wide_prices():
    """Adjusted daily closes for the wider NSE classroom basket."""
    return _read("nse_wide_adjusted")


def load_nifty50_index():
    """Daily NIFTY 50 price-index levels."""
    return _read("nifty50")


def load_nse_factor_indices():
    """Daily levels for five NIFTY index exposures used as factor proxies."""
    return _read("nse_factor_indices")


def load_nse_turnover():
    """Vendor close multiplied by reported volume, in INR."""
    return _read("nse_turnover_inr")


def load_nse_volatility_proxy():
    """Lagged stock realized volatility scaled by the India VIX regime."""
    annualized = (
        load_nse_core_prices().pct_change(fill_method=None)
        .rolling(60, min_periods=40).std().mul(np.sqrt(252)).shift(1)
    )
    vix = _read("india_vix")["INDIA_VIX"].reindex(annualized.index).ffill().shift(1)
    regime = vix / vix.rolling(60, min_periods=20).median()
    return annualized.mul(regime.clip(0.4, 2.5), axis=0).dropna().clip(lower=0.01)


def synthetic_panel_on_nse_sessions(panel):
    """Retain skfolio's simulated fields while applying observed NSE dates."""
    from skfolio.containers import AssetPanel

    dates = load_nifty50_index().index[-panel.n_observations:]
    return AssetPanel(
        fields=panel.fields,
        observations=dates.to_numpy(),
        asset_names=panel.asset_names,
        active_mask=panel.active_mask,
        estimation_mask=panel.estimation_mask,
    )
