# validation for credit risk.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "obligor_id",
    "probability_of_default",
    "loss_given_default",
    "exposure_at_default",
    "expected_loss",
)

numeric_columns = (
    "probability_of_default",
    "loss_given_default",
    "exposure_at_default",
    "expected_loss",
    "stress_loss",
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

    identity_frame = working_frame.dropna(subset=["probability_of_default", "loss_given_default", "exposure_at_default", "expected_loss"])
    if not identity_frame.empty:
        implied_expected_loss = identity_frame["probability_of_default"] * identity_frame["loss_given_default"] * identity_frame["exposure_at_default"]
        residual_series = identity_frame["expected_loss"] - implied_expected_loss
        summary["expected_loss_identity_error_mean"] = float(residual_series.mean())
        summary["expected_loss_identity_error_abs_p95"] = float(residual_series.abs().quantile(0.95))

    if "sector" in working_frame.columns and "expected_loss" in working_frame.columns:
        sector_frame = working_frame.dropna(subset=["sector", "expected_loss"])
        if not sector_frame.empty:
            grouped = sector_frame.groupby("sector", dropna=True)["expected_loss"].sum()
            summary["expected_loss_by_sector"] = {str(key): float(value) for key, value in grouped.items()}

    if "probability_of_default" in working_frame.columns:
        pd_series = working_frame["probability_of_default"].dropna()
        if not pd_series.empty:
            summary["high_pd_rate"] = float((pd_series > 0.20).mean())

    if "stress_loss" in working_frame.columns and "expected_loss" in working_frame.columns:
        loss_frame = working_frame.dropna(subset=["stress_loss", "expected_loss"])
        if not loss_frame.empty:
            ratio_series = loss_frame["stress_loss"] / loss_frame["expected_loss"].replace(0, pd.NA)
            ratio_series = ratio_series.dropna()
            if not ratio_series.empty:
                summary["stress_to_expected_loss_ratio_mean"] = float(ratio_series.mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="validation for credit risk")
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
