import json
from datetime import datetime
from pathlib import Path


class AuditLogger:

    def __init__(self, file_path="data/audit_log.jsonl"):
        self.file_path = Path(file_path)

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    def log(self, referral_id, event, details=None):

        record = {
            "timestamp": datetime.now().isoformat(),
            "referral_id": referral_id,
            "event": event,
            "details": details or {}
        }

        with self.file_path.open(
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                json.dumps(record) + "\n"
            )