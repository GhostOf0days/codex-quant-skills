# diagnostics for open outcry hybrid price discovery.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "symbol",
    "venue",
    "mechanism_type",
    "session_phase",
)

numeric_columns = (
    "indicative_price",
    "auction_match_price",
    "continuous_trade_price",
    "auction_imbalance",
    "trade_volume",
    "depth_top5",
    "volatility_1m",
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

    working_frame = working_frame.dropna(subset=["timestamp", "symbol", "venue", "mechanism_type", "session_phase"])
    if working_frame.empty:
        return summary

    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            series = working_frame[column_name].dropna()
            if not series.empty:
                summary[f"{column_name}_mean"] = float(series.mean())
                summary[f"{column_name}_p95"] = float(series.quantile(0.95))

    if {"indicative_price", "auction_match_price"}.issubset(working_frame.columns):
        auction_frame = working_frame.dropna(subset=["indicative_price", "auction_match_price"])
        if not auction_frame.empty:
            drift_series = auction_frame["auction_match_price"] - auction_frame["indicative_price"]
            summary["indicative_to_match_drift_mean"] = float(drift_series.mean())
            summary["indicative_to_match_drift_abs_p95"] = float(drift_series.abs().quantile(0.95))

    if {"auction_match_price", "continuous_trade_price"}.issubset(working_frame.columns):
        transition_frame = working_frame.dropna(subset=["auction_match_price", "continuous_trade_price"])
        if not transition_frame.empty:
            transition_series = transition_frame["continuous_trade_price"] - transition_frame["auction_match_price"]
            summary["auction_to_continuous_slippage_mean"] = float(transition_series.mean())
            summary["auction_to_continuous_slippage_abs_p95"] = float(transition_series.abs().quantile(0.95))

    if {"auction_imbalance", "auction_match_price", "indicative_price"}.issubset(working_frame.columns):
        imbalance_frame = working_frame.dropna(subset=["auction_imbalance", "auction_match_price", "indicative_price"])
        if len(imbalance_frame) > 1:
            drift = imbalance_frame["auction_match_price"] - imbalance_frame["indicative_price"]
            correlation_value = imbalance_frame["auction_imbalance"].corr(drift)
            summary["imbalance_drift_correlation"] = float(correlation_value) if pd.notna(correlation_value) else float("nan")

    phase_counts = working_frame.groupby(["mechanism_type", "session_phase"], dropna=True)["symbol"].count()
    if not phase_counts.empty:
        summary["mechanism_phase_counts"] = {f"{index[0]}::{index[1]}": int(value) for index, value in phase_counts.items()}

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for open outcry hybrid price discovery")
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
