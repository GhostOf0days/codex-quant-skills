# diagnostics for exercise assignment dividend risk.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "underlier",
    "option_type",
    "strike",
    "option_price",
    "intrinsic_value",
    "time_value",
    "days_to_expiry",
    "assignment_flag",
)

numeric_columns = (
    "strike",
    "option_price",
    "intrinsic_value",
    "time_value",
    "days_to_expiry",
    "expected_dividend",
    "assignment_flag",
    "underlier_price",
    "hedge_slippage_bps",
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

    valid_frame = working_frame.dropna(subset=["intrinsic_value", "time_value", "assignment_flag"])
    if not valid_frame.empty:
        exercise_incentive_series = valid_frame["intrinsic_value"] - valid_frame["time_value"]
        summary["exercise_incentive_mean"] = float(exercise_incentive_series.mean())
        summary["exercise_incentive_p95"] = float(exercise_incentive_series.quantile(0.95))

        high_incentive_mask = exercise_incentive_series > 0
        if high_incentive_mask.any():
            assignment_high_incentive_series = valid_frame.loc[high_incentive_mask, "assignment_flag"]
            summary["assignment_rate_high_incentive"] = float((assignment_high_incentive_series > 0).mean())

        summary["assignment_rate_total"] = float((valid_frame["assignment_flag"] > 0).mean())

    if "ex_dividend_date" in working_frame.columns:
        event_frame = working_frame[["timestamp", "ex_dividend_date", "assignment_flag"]].dropna()
        if not event_frame.empty:
            event_frame = event_frame.copy()
            event_frame["ex_dividend_date"] = pd.to_datetime(event_frame["ex_dividend_date"], errors="coerce")
            event_frame = event_frame.dropna(subset=["ex_dividend_date"])
            if not event_frame.empty:
                days_to_event_series = (event_frame["ex_dividend_date"] - event_frame["timestamp"]).dt.days
                near_event_mask = days_to_event_series.between(0, 2)
                if near_event_mask.any():
                    summary["assignment_rate_near_ex_dividend"] = float((event_frame.loc[near_event_mask, "assignment_flag"] > 0).mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for exercise assignment dividend risk")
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
