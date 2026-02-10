# validation for swaps.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "trade_id",
    "swap_type",
    "notional",
    "fixed_rate",
    "floating_rate",
    "market_value",
    "model_value",
    "dv01",
)

numeric_columns = (
    "tenor_years",
    "notional",
    "fixed_rate",
    "floating_rate",
    "discount_factor",
    "market_value",
    "model_value",
    "dv01",
    "basis_spread_bps",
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

    value_frame = working_frame.dropna(subset=["market_value", "model_value"])
    if not value_frame.empty:
        error_series = value_frame["model_value"] - value_frame["market_value"]
        summary["valuation_error_mean"] = float(error_series.mean())
        summary["valuation_error_abs_p95"] = float(error_series.abs().quantile(0.95))

    rate_frame = working_frame.dropna(subset=["fixed_rate", "floating_rate"])
    if not rate_frame.empty:
        net_rate_series = rate_frame["fixed_rate"] - rate_frame["floating_rate"]
        summary["net_rate_mean"] = float(net_rate_series.mean())

    if "swap_type" in working_frame.columns and "dv01" in working_frame.columns:
        type_frame = working_frame.dropna(subset=["swap_type", "dv01"])
        if not type_frame.empty:
            grouped = type_frame.groupby("swap_type", dropna=True)["dv01"].sum()
            summary["dv01_by_swap_type"] = {str(key): float(value) for key, value in grouped.items()}

    if "basis_spread_bps" in working_frame.columns:
        basis_series = working_frame["basis_spread_bps"].dropna()
        if not basis_series.empty:
            summary["basis_jump_rate"] = float((basis_series.abs() > 25.0).mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="validation for swaps")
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
