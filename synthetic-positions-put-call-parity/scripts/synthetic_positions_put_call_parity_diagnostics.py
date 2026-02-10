# diagnostics for synthetic positions put call parity.

import argparse
import json

import numpy as np
import pandas as pd


required_columns = (
    "timestamp",
    "underlier",
    "expiry",
    "strike",
    "call_price",
    "put_price",
    "spot_price",
    "risk_free_rate",
    "time_to_expiry_years",
)

numeric_columns = (
    "strike",
    "call_price",
    "put_price",
    "spot_price",
    "risk_free_rate",
    "dividend_yield",
    "borrow_rate",
    "time_to_expiry_years",
    "fee_bps",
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

    valid_frame = working_frame.dropna(subset=["call_price", "put_price", "spot_price", "strike", "risk_free_rate", "time_to_expiry_years"])
    if not valid_frame.empty:
        forward_factor_series = np.exp(-valid_frame["risk_free_rate"] * valid_frame["time_to_expiry_years"])
        parity_right_side_series = valid_frame["spot_price"] - valid_frame["strike"] * forward_factor_series

        if "dividend_yield" in valid_frame.columns:
            dividend_discount_series = np.exp(-valid_frame["dividend_yield"].fillna(0.0) * valid_frame["time_to_expiry_years"])
            parity_right_side_series = valid_frame["spot_price"] * dividend_discount_series - valid_frame["strike"] * forward_factor_series

        parity_left_side_series = valid_frame["call_price"] - valid_frame["put_price"]
        residual_series = parity_left_side_series - parity_right_side_series

        summary["parity_residual_mean"] = float(residual_series.mean())
        summary["parity_residual_std"] = float(residual_series.std(ddof=1)) if len(residual_series) > 1 else float("nan")
        summary["parity_residual_abs_p95"] = float(residual_series.abs().quantile(0.95))
        summary["residual_breach_rate"] = float((residual_series.abs() > 0.05).mean())

        synthetic_long_series = valid_frame["call_price"] - valid_frame["put_price"]
        summary["synthetic_long_cost_mean"] = float(synthetic_long_series.mean())

    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            column_series = working_frame[column_name].dropna()
            if not column_series.empty:
                summary[f"{column_name}_mean"] = float(column_series.mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for synthetic positions put call parity")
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
