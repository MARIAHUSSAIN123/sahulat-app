import logging
from pathlib import Path

LOG_PATH = Path("logs/app.log")
_configured = False


def get_logger(name="sahulat"):
    """App ke liye logger return karta hai. File handler sirf ek baar add hota hai."""
    global _configured
    logger = logging.getLogger(name)
    if not _configured:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
        handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        ))
        logging.getLogger().addHandler(handler)
        logging.getLogger().setLevel(logging.INFO)
        _configured = True
    return logger