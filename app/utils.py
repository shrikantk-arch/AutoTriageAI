import json
import os
from datetime import datetime
from .config import DECISIONS_LOG


def log_decision(record: dict):
    rec = dict(record)
    rec["timestamp"] = datetime.utcnow().isoformat()
    with open(DECISIONS_LOG, 'a') as f:
        f.write(json.dumps(rec) + "\n")
