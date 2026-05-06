import json
import logging

logger = logging.getLogger(__name__)


def read_json(file_path):
    """Read data from a JSON file and return Python object"""
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
            logger.info(f"Successfully read file: {file_path}")
            return data

    except FileNotFoundError:
        logger.error(f"File not found: {file_path}")
        raise

    except json.JSONDecodeError:
        logger.error(f"Invalid JSON format in file: {file_path}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise