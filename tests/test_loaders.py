from src.data.loaders import load_csv, load_json, load_image_folder
from src.utils.logger import get_logger
import pytest

def test_load_csv():
    df = load_csv("artifacts/sample_data/sample.csv")
    assert len(df) == 3


def test_load_json():
    log = get_logger("data_loaders")
    try:
        data = load_json("artifacts/sample_data/sample.json")
        assert data["name"] == "John Doe"
    except Exception as e:
        log.exception("Failed to load JSON")
        raise e

def test_csv_missing():
    with pytest.raises(FileNotFoundError):
        load_csv("artifacts/sample_data/missing.csv")

def test_image_folder():
    imgs = load_image_folder("artifacts/sample_images")
    assert len(imgs) == 2