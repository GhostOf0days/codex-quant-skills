# diagnostics for volatility skew term structure trading.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "underlier",
    "expiry",
    "strike",
    "implied_vol",
    "delta",
    "vega",
)

numeric_columns = (
    "strike",
    "implied_vol",
    "realized_vol",
    "skew_zscore",
    "term_slope",
    "delta",
    "vega",
    "volga",
    "trade_slippage_bps",
    "pnl",
)


def summarize(data_frame):
    working_frame = data_frame.copy()
    summary = {
        "rows": int(len(working_frame)),
        "columns": list(working_frame.columns),
    }

    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            working_frame[column_name] = pd.to_numeric(working_frame[column_name], errors="coerce")

    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            column_series = working_frame[column_name].dropna()
            if not column_series.empty:
                summary[f"{column_name}_mean"] = float(column_series.mean())
                summary[f"{column_name}_p95"] = float(column_series.quantile(0.95))

    if {"implied_vol", "realized_vol"}.issubset(working_frame.columns):
        vol_frame = working_frame[["implied_vol", "realized_vol"]].dropna()
        if not vol_frame.empty:
            spread_series = vol_frame["implied_vol"] - vol_frame["realized_vol"]
            summary["implied_minus_realized_mean"] = float(spread_series.mean())

    if "vega" in working_frame.columns:
        vega_series = working_frame["vega"].dropna()
        if not vega_series.empty:
            summary["vega_abs_mean"] = float(vega_series.abs().mean())

    if "skew_zscore" in working_frame.columns:
        skew_series = working_frame["skew_zscore"].dropna()
        if not skew_series.empty:
            summary["skew_extreme_rate"] = float((skew_series.abs() > 2.0).mean())

    if "pnl" in working_frame.columns:
        pnl_series = working_frame["pnl"].dropna()
        if not pnl_series.empty:
            cumulative_series = pnl_series.cumsum()
            drawdown_series = cumulative_series - cumulative_series.cummax()
            summary["max_drawdown"] = float(drawdown_series.min())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for volatility skew term structure trading")
    parser.add_argument("input_csv", help="input csv file")
    parser.add_argument("--output", help="optional json output file")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    data_frame = pd.read_csv(arguments.input_csv)

    missing_columns = [column_name for column_name in required_columns if column_name not in data_frame.columns]
    if missing_columns:
        raise SystemExit("missing required columns: " + ", ".join(missing_columns))

    data_frame["timestamp"] = pd.to_datetime(data_frame["timestamp"], errors="coerce")
    data_frame = data_frame.dropna(subset=["timestamp"])

    payload = json.dumps(summarize(data_frame), indent=2, sort_keys=True)
    if arguments.output:
        with open(arguments.output, "w", encoding="utf-8") as output_file:
            output_file.write(payload + "\n")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
