import json


def parse_line(line):
    line = line.strip()
    if not line:
        return None

    try:
        data = json.loads(line)
        return {
            "timestamp": data.get("timestamp"),
            "level": data.get("level"),
            "message": data.get("message"),
        }
    except json.JSONDecodeError:
        parts = line.split(" ", 3)
        if len(parts) >= 4:
            return {
                "timestamp": f"{parts[0]} {parts[1]}",
                "level": parts[2],
                "message": parts[3],
            }
    return None