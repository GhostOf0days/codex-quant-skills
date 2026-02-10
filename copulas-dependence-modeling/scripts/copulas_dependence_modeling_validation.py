# validation for copulas dependence modeling.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "portfolio_id",
    "variable_one",
    "variable_two",
    "copula_family",
    "copula_parameter",
    "tail_dependence_estimate",
    "log_likelihood",
)

numeric_columns = (
    "variable_one",
    "variable_two",
    "copula_parameter",
    "tail_dependence_estimate",
    "log_likelihood",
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
                summary[f"{column_name}_std"] = float(column_series.std(ddof=1)) if len(column_series) > 1 else float("nan")
                summary[f"{column_name}_p95"] = float(column_series.quantile(0.95))

    pair_frame = working_frame.dropna(subset=["variable_one", "variable_two"])
    if len(pair_frame) > 1:
        summary["pearson_corr"] = float(pair_frame["variable_one"].corr(pair_frame["variable_two"], method="pearson"))
        summary["spearman_corr"] = float(pair_frame["variable_one"].corr(pair_frame["variable_two"], method="spearman"))

        upper_one = pair_frame["variable_one"].quantile(0.95)
        upper_two = pair_frame["variable_two"].quantile(0.95)
        lower_one = pair_frame["variable_one"].quantile(0.05)
        lower_two = pair_frame["variable_two"].quantile(0.05)

        upper_joint = (pair_frame["variable_one"] >= upper_one) & (pair_frame["variable_two"] >= upper_two)
        lower_joint = (pair_frame["variable_one"] <= lower_one) & (pair_frame["variable_two"] <= lower_two)
        summary["upper_tail_coexceedance_rate"] = float(upper_joint.mean())
        summary["lower_tail_coexceedance_rate"] = float(lower_joint.mean())

    if "copula_family" in working_frame.columns and "log_likelihood" in working_frame.columns:
        family_frame = working_frame.dropna(subset=["copula_family", "log_likelihood"])
        if not family_frame.empty:
            grouped = family_frame.groupby("copula_family", dropna=True)["log_likelihood"].mean()
            summary["mean_log_likelihood_by_family"] = {str(key): float(value) for key, value in grouped.items()}

    if "copula_parameter" in working_frame.columns and "regime_label" in working_frame.columns:
        regime_frame = working_frame.dropna(subset=["copula_parameter", "regime_label"])
        if not regime_frame.empty:
            grouped = regime_frame.groupby("regime_label", dropna=True)["copula_parameter"].mean()
            summary["mean_parameter_by_regime"] = {str(key): float(value) for key, value in grouped.items()}

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="validation for copulas dependence modeling")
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
