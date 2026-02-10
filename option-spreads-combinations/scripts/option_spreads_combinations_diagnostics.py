# diagnostics for option spreads combinations.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "strategy_id",
    "structure_type",
    "net_premium",
    "max_gain",
    "max_loss",
    "delta",
    "gamma",
    "vega",
    "theta",
)

numeric_columns = (
    "net_premium",
    "max_gain",
    "max_loss",
    "delta",
    "gamma",
    "vega",
    "theta",
    "slippage_bps",
    "margin_requirement",
    "realized_pnl",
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

    if {"max_gain", "max_loss"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["max_gain", "max_loss"]].dropna()
        expectancy_ratio_series = aligned_frame["max_gain"] / aligned_frame["max_loss"].replace(0, pd.NA)
        expectancy_ratio_series = expectancy_ratio_series.dropna()
        summary["gain_loss_ratio_mean"] = float(expectancy_ratio_series.mean()) if not expectancy_ratio_series.empty else float("nan")

    if {"delta", "gamma", "vega", "theta"}.issubset(working_frame.columns):
        greek_frame = working_frame[["delta", "gamma", "vega", "theta"]].dropna()
        if not greek_frame.empty:
            greek_abs_sum_series = greek_frame.abs().sum(axis=1)
            summary["greek_concentration_mean"] = float(greek_abs_sum_series.mean())

    if "structure_type" in working_frame.columns and "realized_pnl" in working_frame.columns:
        structure_frame = working_frame[["structure_type", "realized_pnl"]].dropna()
        if not structure_frame.empty:
            structure_group = structure_frame.groupby("structure_type", dropna=True)["realized_pnl"].mean()
            summary["mean_pnl_by_structure"] = {str(key): float(value) for key, value in structure_group.items()}

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for option spreads combinations")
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
