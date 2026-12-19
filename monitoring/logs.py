

import json
import logging
import time
import uuid

logger = logging.getLogger("campus_help_desk")

if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)

logger.setLevel(logging.INFO)


def log_event(event, **fields):

    record = {
        "timestamp": time.time(),
        "event": event,
        "request_id": uuid.uuid4().hex[:8],
        **fields
    }

    logger.info(
        json.dumps(record, ensure_ascii=False)
    )

    return record
