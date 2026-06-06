import argparse
import csv
import sys
from analyzer import calculate_metrics, is_within_time_range
from parser import parse_line


def export_to_csv(filepath, metrics):
    with open(filepath, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["metric", "value"])
        writer.writerow(["total_logs", metrics["total_logs"]])
        writer.writerow(["errors", metrics["counts"]["ERROR"]])
        writer.writerow(["warnings", metrics["counts"]["WARNING"]])
        writer.writerow(["info", metrics["counts"]["INFO"]])
        writer.writerow(["most_common_error", metrics["most_common_error"]])


def main():
    parser = argparse.ArgumentParser(description="Cloud Log Analyzer CLI")
    parser.add_argument(
        "-file", required=True, help="Path to the log file to analyze"
    )
    parser.add_argument(
        "--level", help="Filter logs by level (ERROR, WARNING, INFO)"
    )
    parser.add_argument("--from-time", dest="from_time", help="Start time")
    parser.add_argument("--to-time", dest="to_time", help="End time")
    parser.add_argument("--export", help="Export summary to a CSV file")

    args = parser.parse_args()

    processed_logs = []

    try:
        with open(args.file, "r") as file:
            for line in file:
                log_data = parse_line(line)
                if not log_data:
                    continue

                if args.level and log_data["level"] != args.level:
                    continue

                if args.from_time or args.to_time:
                    if not is_within_time_range(
                        log_data["timestamp"], args.from_time, args.to_time
                    ):
                        continue

                processed_logs.append(log_data)
    except FileNotFoundError:
        print(f"Error: The file '{args.file}' was not found.")
        sys.exit(1)

    metrics = calculate_metrics(processed_logs)

    print(f"Total logs:           {metrics['total_logs']}")
    print(f"Errors:               {metrics['counts']['ERROR']}")
    print(f"Warnings:             {metrics['counts']['WARNING']}")
    print(f"Info:                 {metrics['counts']['INFO']}")
    print(f"Most frequent error:  \"{metrics['most_common_error']}\"")

    formatted_times = ", ".join(metrics["failure_timestamps"][:5])
    print(f"Failure timestamps:   {formatted_times}...")

    if args.export:
        export_to_csv(args.export, metrics)
        print(f"\n[Success] Summary exported to {args.export}")


if __name__ == "__main__":
    main()