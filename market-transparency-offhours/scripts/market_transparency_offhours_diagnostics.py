# diagnostics for market transparency offhours.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "instrument",
    "session",
    "venue",
    "bid_price",
    "ask_price",
    "trade_price",
    "reported_delay_ms",
    "off_exchange_flag",
)

numeric_columns = (
    "bid_price",
    "ask_price",
    "trade_price",
    "trade_size",
    "reported_delay_ms",
    "benchmark_price",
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

    if {"bid_price", "ask_price"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["bid_price", "ask_price"]].dropna()
        spread_series = aligned_frame["ask_price"] - aligned_frame["bid_price"]
        summary["spread_mean"] = float(spread_series.mean()) if not spread_series.empty else float("nan")
        summary["spread_p95"] = float(spread_series.quantile(0.95)) if not spread_series.empty else float("nan")

    if {"trade_price", "benchmark_price"}.issubset(working_frame.columns):
        aligned_frame = working_frame[["trade_price", "benchmark_price"]].dropna()
        slippage_series = aligned_frame["trade_price"] - aligned_frame["benchmark_price"]
        summary["slippage_mean"] = float(slippage_series.mean()) if not slippage_series.empty else float("nan")

    if "off_exchange_flag" in working_frame.columns:
        flag_series = pd.to_numeric(working_frame["off_exchange_flag"], errors="coerce").dropna()
        if not flag_series.empty:
            summary["off_exchange_share"] = float((flag_series > 0).mean())

    if "session" in working_frame.columns and "reported_delay_ms" in working_frame.columns:
        session_frame = working_frame[["session", "reported_delay_ms"]].dropna()
        if not session_frame.empty:
            summary["reported_delay_ms_by_session"] = {
                str(session_value): float(delay_value)
                for session_value, delay_value in session_frame.groupby("session")["reported_delay_ms"].mean().items()
            }

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for market transparency offhours")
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
