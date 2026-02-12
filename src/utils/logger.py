import logging
from pathlib import Path

def get_logger(name: str):
    Path("artifacts").mkdir(exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        fmt = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        ch = logging.StreamHandler()
        ch.setFormatter(fmt)

        fh = logging.FileHandler("artifacts/app.log")
        fh.setFormatter(fmt)

        logger.addHandler(ch)
        logger.addHandler(fh)

    return logger
