main.py
import json
from datetime import datetime


def iso_to_milliseconds(iso_string):
    dt = datetime.fromisoformat(iso_string.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)


def unify_record(record):
    unified = {}

    # Device ID mapping
    unified["device_id"] = record.get("deviceId") or record.get("id")

    # Temperature mapping
    unified["temperature"] = record.get("temperature") or record.get("temp")

    # Pressure mapping
    unified["pressure"] = record.get("pressure") or record.get("press")

    # Timestamp handling
    timestamp = record.get("timestamp")

    if isinstance(timestamp, str):
        unified["timestamp"] = iso_to_milliseconds(timestamp)
    else:
        unified["timestamp"] = timestamp

    return unified


def main():
    with open("data-1.json") as f1:
        data1 = json.load(f1)

    with open("data-2.json") as f2:
        data2 = json.load(f2)

    unified_data = []

    for record in data1:
        unified_data.append(unify_record(record))

    for record in data2:
        unified_data.append(unify_record(record))

    with open("data-result.json", "w") as outfile:
        json.dump(unified_data, outfile, indent=4)


if __name__ == "__main__":
    main()
