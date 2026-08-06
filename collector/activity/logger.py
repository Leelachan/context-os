import json
from dataclasses import asdict
from pathlib import Path

LOG_FILE = Path("activity_log.jsonl")


def log_activity(activity):
    """
    Save one activity event as a JSON line.
    """

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        json.dump(asdict(activity), file, default=str)
        file.write("\n")