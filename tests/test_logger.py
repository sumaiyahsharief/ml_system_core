from pathlib import Path
from src.utils.logger import get_logger

def test_logger_writes_file():
    log = get_logger("unit_test_logger")
    log.info("test message")

    log_file = Path("artifacts/app.log")
    assert log_file.exists()

    content = log_file.read_text()
    assert "test message" in content

