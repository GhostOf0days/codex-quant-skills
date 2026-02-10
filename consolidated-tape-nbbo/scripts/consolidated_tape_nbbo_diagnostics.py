# diagnostics for consolidated tape nbbo.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "symbol",
    "venue",
    "bid_price",
    "ask_price",
    "bid_size",
    "ask_size",
)

numeric_columns = (
    "bid_price",
    "ask_price",
    "bid_size",
    "ask_size",
    "trade_price",
    "trade_size",
    "sip_latency_ms",
    "direct_latency_ms",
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

    working_frame = working_frame.dropna(subset=["symbol", "venue", "timestamp", "bid_price", "ask_price"])
    if working_frame.empty:
        return summary

    working_frame["quote_spread"] = working_frame["ask_price"] - working_frame["bid_price"]
    summary["quote_spread_mean"] = float(working_frame["quote_spread"].mean())
    summary["quote_spread_p95"] = float(working_frame["quote_spread"].quantile(0.95))

    locked_crossed_mask = working_frame["ask_price"] <= working_frame["bid_price"]
    summary["locked_crossed_rate"] = float(locked_crossed_mask.mean())

    grouped = working_frame.groupby(["timestamp", "symbol"], dropna=True)
    nbbo_bid_series = grouped["bid_price"].transform("max")
    nbbo_ask_series = grouped["ask_price"].transform("min")
    working_frame["nbbo_bid"] = nbbo_bid_series
    working_frame["nbbo_ask"] = nbbo_ask_series
    working_frame["nbbo_spread"] = working_frame["nbbo_ask"] - working_frame["nbbo_bid"]

    valid_nbbo_frame = working_frame.dropna(subset=["nbbo_spread"])
    if not valid_nbbo_frame.empty:
        summary["nbbo_spread_mean"] = float(valid_nbbo_frame["nbbo_spread"].mean())
        summary["nbbo_locked_crossed_rate"] = float((valid_nbbo_frame["nbbo_spread"] <= 0).mean())

    if "trade_price" in working_frame.columns:
        trade_frame = working_frame.dropna(subset=["trade_price", "nbbo_bid", "nbbo_ask"])
        if not trade_frame.empty:
            trade_through_mask = (trade_frame["trade_price"] < trade_frame["nbbo_bid"]) | (trade_frame["trade_price"] > trade_frame["nbbo_ask"])
            summary["trade_through_rate"] = float(trade_through_mask.mean())

    if {"sip_latency_ms", "direct_latency_ms"}.issubset(working_frame.columns):
        latency_frame = working_frame.dropna(subset=["sip_latency_ms", "direct_latency_ms"])
        if not latency_frame.empty:
            latency_diff_series = latency_frame["sip_latency_ms"] - latency_frame["direct_latency_ms"]
            summary["latency_diff_mean_ms"] = float(latency_diff_series.mean())
            summary["latency_diff_p95_ms"] = float(latency_diff_series.quantile(0.95))

    venue_counts = working_frame.groupby("symbol", dropna=True)["venue"].nunique()
    if not venue_counts.empty:
        summary["mean_venue_coverage_per_symbol"] = float(venue_counts.mean())

    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            column_series = working_frame[column_name].dropna()
            if not column_series.empty:
                summary[f"{column_name}_mean"] = float(column_series.mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for consolidated tape nbbo")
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
