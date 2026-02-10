# diagnostics for mbp mbo level data.

import argparse
import json

import pandas as pd


required_columns = (
    "timestamp",
    "symbol",
    "venue",
    "book_type",
    "level",
    "side",
    "price",
    "size",
    "sequence_number",
)

numeric_columns = (
    "level",
    "price",
    "size",
    "order_count",
    "sequence_number",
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

    working_frame = working_frame.dropna(subset=["timestamp", "symbol", "venue", "book_type", "side", "level", "price", "size"])
    if working_frame.empty:
        return summary

    for column_name in numeric_columns:
        if column_name in working_frame.columns:
            column_series = working_frame[column_name].dropna()
            if not column_series.empty:
                summary[f"{column_name}_mean"] = float(column_series.mean())
                summary[f"{column_name}_p95"] = float(column_series.quantile(0.95))

    top_level_frame = working_frame[working_frame["level"] == 1]
    if not top_level_frame.empty:
        bid_frame = top_level_frame[top_level_frame["side"].str.lower() == "bid"]
        ask_frame = top_level_frame[top_level_frame["side"].str.lower() == "ask"]
        if not bid_frame.empty and not ask_frame.empty:
            bid_best = bid_frame.groupby(["timestamp", "symbol", "venue"], dropna=True)["price"].max().rename("best_bid")
            ask_best = ask_frame.groupby(["timestamp", "symbol", "venue"], dropna=True)["price"].min().rename("best_ask")
            joined = pd.concat([bid_best, ask_best], axis=1).dropna()
            if not joined.empty:
                spread_series = joined["best_ask"] - joined["best_bid"]
                summary["top_level_spread_mean"] = float(spread_series.mean())
                summary["top_level_crossed_rate"] = float((spread_series <= 0).mean())

    depth_frame = working_frame[working_frame["level"] <= 5]
    if not depth_frame.empty:
        side_depth = depth_frame.groupby(["timestamp", "symbol", "venue", "side"], dropna=True)["size"].sum().unstack("side")
        if not side_depth.empty and "bid" in [str(column).lower() for column in side_depth.columns]:
            side_depth.columns = [str(column).lower() for column in side_depth.columns]
            if "bid" in side_depth.columns and "ask" in side_depth.columns:
                depth_total = side_depth["bid"] + side_depth["ask"]
                imbalance = (side_depth["bid"] - side_depth["ask"]) / depth_total.replace(0, pd.NA)
                imbalance = imbalance.dropna()
                if not imbalance.empty:
                    summary["depth_imbalance_mean"] = float(imbalance.mean())
                    summary["depth_imbalance_abs_p95"] = float(imbalance.abs().quantile(0.95))

    if "sequence_number" in working_frame.columns:
        sequence_frame = working_frame.sort_values(["symbol", "venue", "timestamp", "sequence_number"]).copy()
        sequence_frame["sequence_diff"] = sequence_frame.groupby(["symbol", "venue"], dropna=True)["sequence_number"].diff()
        diff_series = sequence_frame["sequence_diff"].dropna()
        if not diff_series.empty:
            summary["sequence_gap_rate"] = float((diff_series > 1).mean())
            summary["out_of_order_rate"] = float((diff_series < 0).mean())

    if "book_type" in working_frame.columns:
        mbp_count = int((working_frame["book_type"].str.lower() == "mbp").sum())
        mbo_count = int((working_frame["book_type"].str.lower() == "mbo").sum())
        total_count = mbp_count + mbo_count
        if total_count > 0:
            summary["mbp_share"] = float(mbp_count / total_count)
            summary["mbo_share"] = float(mbo_count / total_count)

    return summary


def parse_arguments():
    parser = argparse.ArgumentParser(description="diagnostics for mbp mbo level data")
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
