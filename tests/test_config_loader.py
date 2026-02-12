from src.config.config_loader import load_config

def test_load():
    cfg = load_config("configs/base.yaml")
    assert cfg["app"]["name"] == "ml_core"
