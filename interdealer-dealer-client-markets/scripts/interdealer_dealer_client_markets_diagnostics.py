# diagnostics for interdealer dealer client markets.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "instrument",
    "venue_channel",
    "quote_spread_bps",
    "response_time_ms",
    "hit_ratio",
    "fill_rate",
    "reject_rate",
)

numeric_columns = (
    "quote_spread_bps",
    "response_time_ms",
    "hit_ratio",
    "fill_rate",
    "reject_rate",
    "slippage_bps",
    "information_leak_score",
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

    if "venue_channel" in working_frame.columns:
        channel_frame = working_frame[["venue_channel"] + [column for column in ["response_time_ms", "reject_rate", "hit_ratio"] if column in working_frame.columns]].copy()
        channel_frame = channel_frame.dropna(subset=["venue_channel"])
        if not channel_frame.empty:
            grouped = channel_frame.groupby("venue_channel", dropna=True)
            if "response_time_ms" in channel_frame.columns:
                summary["response_time_ms_by_channel"] = {str(key): float(value) for key, value in grouped["response_time_ms"].mean().items()}
            if "reject_rate" in channel_frame.columns:
                summary["reject_rate_by_channel"] = {str(key): float(value) for key, value in grouped["reject_rate"].mean().items()}
            if "hit_ratio" in channel_frame.columns:
                summary["hit_ratio_by_channel"] = {str(key): float(value) for key, value in grouped["hit_ratio"].mean().items()}

    if "reject_rate" in working_frame.columns:
        reject_series = working_frame["reject_rate"].dropna()
        if not reject_series.empty:
            summary["reject_rate_breach_rate"] = float((reject_series > 0.2).mean())

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for interdealer dealer client markets")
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
