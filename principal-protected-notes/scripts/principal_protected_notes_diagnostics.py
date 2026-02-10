# diagnostics for principal protected notes.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "note_id",
    "note_price",
    "bond_floor",
    "option_cost",
    "participation_rate",
    "issuer_spread_bps",
)

numeric_columns = (
    "note_price",
    "bond_floor",
    "option_cost",
    "participation_rate",
    "issuer_spread_bps",
    "implied_vol",
    "delta",
    "gamma",
    "vega",
    "hedge_slippage_bps",
    "payoff_error_bps",
)


def summarize(data_frame):
    working_frame = data_frame.copy()
    summary = {
        "rows": int(len(working_frame)),
        "columns": list(working_frame.columns),
    }

    available_numeric_columns = []
    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            converted_series = pd.to_numeric(working_frame[column_name], errors="coerce")
            working_frame[column_name] = converted_series
            if converted_series.notna().any():
                available_numeric_columns.append(column_name)

    for column_name in available_numeric_columns:
        column_series = working_frame[column_name].dropna()
        summary[f"{column_name}_mean"] = float(column_series.mean()) if not column_series.empty else float("nan")
        summary[f"{column_name}_std"] = float(column_series.std(ddof=1)) if len(column_series) > 1 else float("nan")
        summary[f"{column_name}_p95"] = float(column_series.quantile(0.95)) if not column_series.empty else float("nan")

    if {"note_price", "bond_floor", "option_cost"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["note_price", "bond_floor", "option_cost"]].dropna()
        decomposition_error_series = aligned_frame["note_price"] - (aligned_frame["bond_floor"] + aligned_frame["option_cost"])
        summary["decomposition_error_mean"] = float(decomposition_error_series.mean()) if not decomposition_error_series.empty else float("nan")
        summary["decomposition_error_abs_mean"] = float(decomposition_error_series.abs().mean()) if not decomposition_error_series.empty else float("nan")

    if {"issuer_spread_bps", "note_price"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["issuer_spread_bps", "note_price"]].dropna()
        if len(aligned_frame) > 1:
            summary["issuer_spread_note_price_corr"] = float(aligned_frame["issuer_spread_bps"].corr(aligned_frame["note_price"]))

    if "hedge_slippage_bps" in working_frame.columns:
        slippage_series = working_frame["hedge_slippage_bps"].dropna()
        if not slippage_series.empty:
            summary["hedge_slippage_breach_rate"] = float((slippage_series.abs() > 25.0).mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for principal protected notes")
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
