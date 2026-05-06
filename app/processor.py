import logging
from app.file_handler import read_json

logger = logging.getLogger(__name__)


def process_users(file_path):
    users = read_json(file_path)

    for user in users:
        logger.info(f"Processing user ID: {user['id']}")
        print(f"User ID: {user['id']}, Name: {user['name']}")