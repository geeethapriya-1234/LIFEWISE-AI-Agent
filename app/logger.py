
import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "outputs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "agent.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def log_activity(message):
    logging.info(message)

def log_error(message):
    logging.error(message)


if __name__ == "__main__":
    log_activity("Orchestrate Agent started.")
    log_activity("Tool execution completed.")
    log_error("Example error for testing.")

    print("Agent logger working!")
    print("Log file:", LOG_FILE)
