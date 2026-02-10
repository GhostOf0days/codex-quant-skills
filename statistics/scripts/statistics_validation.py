# validation for statistics.

import argparse
import json
import math

import pandas as pd


required_columns = (
    "timestamp",
    "experiment_id",
    "observed_value",
    "predicted_value",
    "residual_value",
    "test_statistic",
    "p_value",
    "confidence_interval_low",
    "confidence_interval_high",
)

numeric_columns = (
    "observed_value",
    "predicted_value",
    "residual_value",
    "test_statistic",
    "p_value",
    "confidence_interval_low",
    "confidence_interval_high",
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

    residual_frame = working_frame.dropna(subset=["residual_value"])
    if not residual_frame.empty:
        residual_series = residual_frame["residual_value"]
        residual_absolute_series = residual_series.abs()
        summary["residual_mean"] = float(residual_series.mean())
        summary["residual_mae"] = float(residual_absolute_series.mean())
        summary["residual_rmse"] = float(math.sqrt((residual_series.pow(2)).mean()))

        if len(residual_series) > 1:
            residual_standard_deviation = float(residual_series.std(ddof=1))
            summary["residual_std"] = residual_standard_deviation
            summary["residual_lag1_autocorr"] = float(residual_series.autocorr(lag=1))
            summary["residual_skew"] = float(residual_series.skew())
            summary["residual_kurtosis"] = float(residual_series.kurt())

            if residual_standard_deviation > 0:
                residual_zscore = residual_absolute_series / residual_standard_deviation
                summary["residual_outlier_rate_3sigma"] = float((residual_zscore > 3.0).mean())

    coverage_frame = working_frame.dropna(
        subset=[
            "observed_value",
            "confidence_interval_low",
            "confidence_interval_high",
        ]
    )
    if not coverage_frame.empty:
        lower_bound_series = coverage_frame["confidence_interval_low"]
        upper_bound_series = coverage_frame["confidence_interval_high"]
        observed_series = coverage_frame["observed_value"]

        interval_ordering_series = lower_bound_series <= upper_bound_series
        summary["interval_ordering_rate"] = float(interval_ordering_series.mean())

        valid_interval_frame = coverage_frame[interval_ordering_series]
        if not valid_interval_frame.empty:
            valid_lower_series = valid_interval_frame["confidence_interval_low"]
            valid_upper_series = valid_interval_frame["confidence_interval_high"]
            valid_observed_series = valid_interval_frame["observed_value"]

            coverage_indicator = (valid_observed_series >= valid_lower_series) & (valid_observed_series <= valid_upper_series)
            interval_width_series = valid_upper_series - valid_lower_series

            summary["confidence_interval_coverage_rate"] = float(coverage_indicator.mean())
            summary["confidence_interval_width_mean"] = float(interval_width_series.mean())
            summary["confidence_interval_width_p95"] = float(interval_width_series.quantile(0.95))

    pvalue_frame = working_frame.dropna(subset=["p_value"])
    if not pvalue_frame.empty:
        pvalue_series = pvalue_frame["p_value"]
        summary["p_value_median"] = float(pvalue_series.median())
        summary["p_value_below_0_05_rate"] = float((pvalue_series <= 0.05).mean())
        summary["p_value_below_0_01_rate"] = float((pvalue_series <= 0.01).mean())

    prediction_frame = working_frame.dropna(subset=["observed_value", "predicted_value"])
    if len(prediction_frame) > 1:
        observed_series = prediction_frame["observed_value"]
        predicted_series = prediction_frame["predicted_value"]

        total_sum_of_squares = float(((observed_series - observed_series.mean()).pow(2)).sum())
        residual_sum_of_squares = float(((observed_series - predicted_series).pow(2)).sum())
        if total_sum_of_squares > 0:
            summary["prediction_r_squared"] = float(1.0 - (residual_sum_of_squares / total_sum_of_squares))

        correlation_value = observed_series.corr(predicted_series)
        if pd.notna(correlation_value):
            summary["prediction_correlation"] = float(correlation_value)

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="validation for statistics")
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
