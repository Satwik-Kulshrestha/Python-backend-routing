# from app.logger import setup_logger
# from app.processor import process_users

# if __name__ == "__main__":
#     logger = setup_logger()
#     logger.info("Application started")

#     try:
#         process_users("data/sample.json")
#     except Exception:
#         logger.exception("Application crashed due to an error")



import sys
import os
import argparse

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.logger import setup_logger
from app.processor import process_users


def main():
    parser = argparse.ArgumentParser(
        description="Python Automation Tool"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input JSON file"
    )

    args = parser.parse_args()

    logger = setup_logger()
    logger.info("Application started")

    try:
        process_users(args.input)
    except Exception:
        logger.exception("Application crashed")


if __name__ == "__main__":
    main()