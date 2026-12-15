"""Application configuration for Taskboard."""

import os

# TEST DATA ONLY: fake credentials seeded for CodeGuardian AI evaluation. Not real secrets.
AWS_ACCESS_KEY_ID = "AKIAQ3EGX7TESTDATA4Z"
SECRET_KEY = "9f8Kq2LmZx7Vb3NwT5rYc1Hd6Jp0Ae4U"

DATABASE_PATH = os.environ.get("TASKBOARD_DB", "taskboard.db")
REPORT_DIR = os.environ.get("TASKBOARD_REPORTS", "reports")
