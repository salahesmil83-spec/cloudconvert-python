import logging
import json

logger = logging.getLogger("sisa")
handler = logging.StreamHandler()
formatter = logging.Formatter('%(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)

def audit_event(event: str, payload: dict):
    logger.info(json.dumps({"event": event, "payload": payload}))
