import logging
import re

class RedactingFilter(logging.Filter):
    """Filter that redacts potential secret-like substrings from log records."""
    SECRET_PATTERN = re.compile(r"(<GH_SECRET:[^>]+>|(?i)\b(api[_-]?key|secret|token|password)\b[:=]?\s*[^\s,;]+)")

    def filter(self, record: logging.LogRecord) -> bool:
        if record.args:
            try:
                record.msg = record.msg % record.args
                record.args = ()
            except Exception:
                pass
        record.msg = self.SECRET_PATTERN.sub("<REDACTED>", str(record.msg))
        return True


def get_logger(name: str = __name__) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logger.addFilter(RedactingFilter())
    logger.setLevel(logging.INFO)
    return logger
