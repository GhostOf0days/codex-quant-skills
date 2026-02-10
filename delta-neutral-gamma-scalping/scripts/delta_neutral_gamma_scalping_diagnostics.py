# diagnostics for delta neutral gamma scalping.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "book_id",
    "position_delta",
    "position_gamma",
    "hedge_quantity",
    "hedge_price",
    "hedge_slippage_bps",
    "pnl",
)

numeric_columns = (
    "underlier_price",
    "position_delta",
    "position_gamma",
    "position_vega",
    "position_theta",
    "hedge_quantity",
    "hedge_price",
    "hedge_slippage_bps",
    "realized_vol",
    "implied_vol",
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

    if "position_delta" in working_frame.columns:
        delta_series = working_frame["position_delta"].dropna()
        if not delta_series.empty:
            summary["delta_band_breach_rate"] = float((delta_series.abs() > 0.1).mean())
            summary["absolute_delta_mean"] = float(delta_series.abs().mean())

    if {"realized_vol", "implied_vol"}.issubset(working_frame.columns):
        vol_frame = working_frame[["realized_vol", "implied_vol"]].dropna()
        if not vol_frame.empty:
            spread_series = vol_frame["realized_vol"] - vol_frame["implied_vol"]
            summary["realized_minus_implied_vol_mean"] = float(spread_series.mean())

    if {"position_gamma", "underlier_price"}.issubset(working_frame.columns):
        gamma_frame = working_frame[["position_gamma", "underlier_price"]].dropna()
        if not gamma_frame.empty:
            gamma_notional_series = gamma_frame["position_gamma"] * gamma_frame["underlier_price"].pow(2)
            summary["gamma_notional_mean"] = float(gamma_notional_series.mean())

    if "pnl" in working_frame.columns:
        pnl_series = working_frame["pnl"].dropna()
        if not pnl_series.empty:
            cumulative_series = pnl_series.cumsum()
            drawdown_series = cumulative_series - cumulative_series.cummax()
            summary["max_drawdown"] = float(drawdown_series.min())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for delta neutral gamma scalping")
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
