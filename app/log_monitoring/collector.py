
"""Application log collection for ZENTRIX AI."""

from pathlib import Path
from datetime import datetime, timezone


SUPPORTED_EXTENSIONS = {".log", ".txt"}


def collect_logs(log_path: str, limit: int = 500) -> dict:
    """Read recent lines from a user-provided application log file."""

    path = Path(log_path)

    if not path.exists():
        return {
            "status": "error",
            "message": "Log file does not exist.",
            "events": [],
            "total_lines": 0,
        }

    if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return {
            "status": "error",
            "message": "Provide an existing .log or .txt file.",
            "events": [],
            "total_lines": 0,
        }

    try:
        with path.open("r", encoding="utf-8", errors="replace") as file:
            lines = file.readlines()[-max(1, min(limit, 5000)):]

        events = [
            {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "line_number_in_batch": index,
                "message": line.strip(),
            }
            for index, line in enumerate(lines, start=1)
            if line.strip()
        ]

        return {
            "status": "success",
            "file_name": path.name,
            "events": events,
            "total_lines": len(events),
        }

    except OSError as exc:
        return {
            "status": "error",
            "message": str(exc),
            "events": [],
            "total_lines": 0,
        }
