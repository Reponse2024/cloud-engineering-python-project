from datetime import datetime


def is_within_time_range(timestamp_str, from_str, to_str):
    try:
        log_time = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        if from_str and log_time < datetime.strptime(from_str, "%Y-%m-%d %H:%M"):
            return False
        if to_str and log_time > datetime.strptime(to_str, "%Y-%m-%d %H:%M"):
            return False
    except ValueError:
        return False
    return True


def calculate_metrics(log_data_list):
    total_logs = len(log_data_list)
    counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}
    error_messages = {}
    failure_timestamps = []

    for log in log_data_list:
        lvl = log["level"]
        if lvl in counts:
            counts[lvl] += 1

        if lvl == "ERROR":
            msg = log["message"]
            error_messages[msg] = error_messages.get(msg, 0) + 1

            time_part = log["timestamp"].split(" ")[-1]
            failure_timestamps.append(time_part)

    most_common_error = "None"
    if error_messages:
        most_common_error = max(error_messages, key=error_messages.get)

    return {
        "total_logs": total_logs,
        "counts": counts,
        "most_common_error": most_common_error,
        "failure_timestamps": failure_timestamps,
    }