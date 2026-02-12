from src.config.config_loader import load_config

cfg = load_config("configs/base.yaml")
print(cfg["app"]["name"])
print(cfg["data"]["input_path"])
print(cfg["data"]["output_path"])