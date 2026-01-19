import logging

LOGGER_NAME = "fake_useragent"
logger = logging.getLogger(LOGGER_NAME)

# Default to WARNING to stay quiet unless explicitly configured.
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(levelname)s:%(name)s:%(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
logger.setLevel(logging.WARNING)
