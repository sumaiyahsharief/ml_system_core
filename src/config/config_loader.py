import yaml
from pathlib import Path

def load_config(path: str) -> dict:
    p = Path(path)

    if not p.exists():
        raise FileNotFoundError("config not found")

    with open(p, "r") as f:
        data = yaml.safe_load(f)

    if not isinstance(data, dict):
        raise ValueError("config should be a dict")

    if "app" not in data:
        raise ValueError("missing app section")

    return data
