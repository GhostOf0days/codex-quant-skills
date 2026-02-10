# diagnostics for conversion reversal box arbitrage.

import argparse
import json

import numpy as np
import pandas as pd


required_columns = (
    "timestamp",
    "underlier",
    "expiry",
    "strike_low",
    "strike_high",
    "call_low",
    "put_low",
    "call_high",
    "put_high",
    "risk_free_rate",
)

numeric_columns = (
    "strike_low",
    "strike_high",
    "call_low",
    "put_low",
    "call_high",
    "put_high",
    "spot_price",
    "borrow_rate",
    "risk_free_rate",
    "transaction_cost_bps",
    "time_to_expiry_years",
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

    required_for_box = ["call_low", "put_low", "call_high", "put_high", "strike_low", "strike_high", "risk_free_rate", "time_to_expiry_years"]
    if all(column_name in working_frame.columns for column_name in required_for_box):
        box_frame = working_frame[required_for_box].dropna()
        if not box_frame.empty:
            box_price_series = (box_frame["call_low"] - box_frame["put_low"]) - (box_frame["call_high"] - box_frame["put_high"])
            strike_diff_series = box_frame["strike_high"] - box_frame["strike_low"]
            safe_box_price_series = box_price_series.replace(0, pd.NA)
            implied_rate_series = -np.log((safe_box_price_series / strike_diff_series).astype(float)) / box_frame["time_to_expiry_years"].replace(0, pd.NA)
            implied_rate_series = implied_rate_series.replace([np.inf, -np.inf], pd.NA).dropna()
            if not implied_rate_series.empty:
                summary["box_implied_rate_mean"] = float(implied_rate_series.mean())
                summary["box_implied_rate_std"] = float(implied_rate_series.std(ddof=1)) if len(implied_rate_series) > 1 else float("nan")

    required_for_conversion = ["call_low", "put_low", "spot_price", "strike_low", "risk_free_rate", "time_to_expiry_years"]
    if all(column_name in working_frame.columns for column_name in required_for_conversion):
        conversion_frame = working_frame[required_for_conversion].dropna()
        if not conversion_frame.empty:
            discount_series = np.exp(-conversion_frame["risk_free_rate"] * conversion_frame["time_to_expiry_years"])
            fair_series = conversion_frame["spot_price"] - conversion_frame["strike_low"] * discount_series
            residual_series = (conversion_frame["call_low"] - conversion_frame["put_low"]) - fair_series
            summary["conversion_residual_abs_p95"] = float(residual_series.abs().quantile(0.95))

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for conversion reversal box arbitrage")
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
