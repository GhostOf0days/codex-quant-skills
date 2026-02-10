# validation for credit analytics.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "issuer_id",
    "tenor_years",
    "bond_spread_bps",
    "cds_spread_bps",
)

numeric_columns = (
    "tenor_years",
    "bond_spread_bps",
    "cds_spread_bps",
    "curve_slope_bps",
    "curve_curvature_bps",
    "rating_score",
    "liquidity_score",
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

    basis_frame = working_frame.dropna(subset=["bond_spread_bps", "cds_spread_bps"])
    if not basis_frame.empty:
        basis_series = basis_frame["bond_spread_bps"] - basis_frame["cds_spread_bps"]
        summary["bond_cds_basis_mean"] = float(basis_series.mean())
        summary["bond_cds_basis_abs_p95"] = float(basis_series.abs().quantile(0.95))

    if "issuer_id" in working_frame.columns:
        issuer_frame = working_frame.dropna(subset=["issuer_id", "bond_spread_bps"])
        if not issuer_frame.empty:
            grouped = issuer_frame.groupby("issuer_id", dropna=True)["bond_spread_bps"].mean()
            summary["mean_bond_spread_by_issuer"] = {str(key): float(value) for key, value in grouped.items()}

    if {"curve_slope_bps", "curve_curvature_bps"}.issubset(working_frame.columns):
        curve_frame = working_frame.dropna(subset=["curve_slope_bps", "curve_curvature_bps"])
        if len(curve_frame) > 1:
            correlation_value = curve_frame["curve_slope_bps"].corr(curve_frame["curve_curvature_bps"])
            summary["curve_slope_curvature_corr"] = float(correlation_value) if pd.notna(correlation_value) else float("nan")

    if "rating_score" in working_frame.columns and "bond_spread_bps" in working_frame.columns:
        rating_frame = working_frame.dropna(subset=["rating_score", "bond_spread_bps"])
        if len(rating_frame) > 1:
            correlation_value = rating_frame["rating_score"].corr(rating_frame["bond_spread_bps"])
            summary["rating_spread_corr"] = float(correlation_value) if pd.notna(correlation_value) else float("nan")

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="validation for credit analytics")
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
