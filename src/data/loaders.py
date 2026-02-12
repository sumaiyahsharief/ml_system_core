from pathlib import Path
from typing import List
import pandas as pd
import json

from src.utils.logger import get_logger

log = get_logger("data_loaders")


def load_csv(path: str) -> pd.DataFrame:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"CSV not found: {path}")

    log.info(f"Loading CSV: {path}")
    df = pd.read_csv(p)

    if df.empty:
        raise ValueError("CSV is empty")

    log.info(f"Loaded CSV shape={df.shape}")
    return df


def load_json(path: str) -> dict:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"JSON not found: {path}")

    log.info(f"Loading JSON: {path}")

    with open(p, "r") as f:
        data = json.load(f)

    if not data:
        raise ValueError("JSON empty")

    return data


def load_image_folder(path: str) -> List[Path]:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError(f"Folder not found: {path}")

    exts = {".png", ".jpg", ".jpeg"}

    files = [f for f in p.iterdir() if f.suffix.lower() in exts]

    if not files:
        raise ValueError("No images found")

    log.info(f"Found {len(files)} images in {path}")
    return files
