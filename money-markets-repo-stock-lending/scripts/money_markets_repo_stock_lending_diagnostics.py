# diagnostics for money markets repo stock lending.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "instrument",
    "repo_rate_bps",
    "gc_rate_bps",
    "borrow_fee_bps",
    "utilization",
    "fail_rate",
    "haircut_pct",
)

numeric_columns = (
    "repo_rate_bps",
    "gc_rate_bps",
    "borrow_fee_bps",
    "utilization",
    "fail_rate",
    "haircut_pct",
    "term_days",
    "inventory_available",
    "collateral_concentration",
    "settlement_delay_ms",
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

    if {"repo_rate_bps", "gc_rate_bps"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["repo_rate_bps", "gc_rate_bps"]].dropna()
        specialness_series = aligned_frame["gc_rate_bps"] - aligned_frame["repo_rate_bps"]
        summary["specialness_bps_mean"] = float(specialness_series.mean()) if not specialness_series.empty else float("nan")
        summary["specialness_bps_p95"] = float(specialness_series.quantile(0.95)) if not specialness_series.empty else float("nan")

    if {"repo_rate_bps", "borrow_fee_bps"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["repo_rate_bps", "borrow_fee_bps"]].dropna()
        all_in_financing_series = aligned_frame["repo_rate_bps"] + aligned_frame["borrow_fee_bps"]
        summary["all_in_financing_bps_mean"] = float(all_in_financing_series.mean()) if not all_in_financing_series.empty else float("nan")

    if "utilization" in working_frame.columns:
        utilization_series = working_frame["utilization"].dropna()
        if not utilization_series.empty:
            summary["utilization_breach_rate"] = float((utilization_series > 0.9).mean())

    if "fail_rate" in working_frame.columns:
        fail_rate_series = working_frame["fail_rate"].dropna()
        if not fail_rate_series.empty:
            summary["fail_rate_breach_rate"] = float((fail_rate_series > 0.02).mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for money markets repo stock lending")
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
