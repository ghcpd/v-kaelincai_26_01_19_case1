import logging
import os


def get_logger(name: str = "fake_useragent") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        # Basic stderr handler; allow user to configure externally
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    # Default level can be overridden by environment variable
    level_name = os.getenv("FAKE_USERAGENT_LOG_LEVEL", "WARNING").upper()
    try:
        logger.setLevel(getattr(logging, level_name))
    except AttributeError:
        logger.setLevel(logging.WARNING)
    return logger
