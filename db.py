"""Database connection for the Hotel Management System.

Credentials are read from environment variables so that no password is stored
in the source code:

    HMS_DB_HOST      MySQL host      (default: localhost)
    HMS_DB_USER      MySQL username  (default: root)
    HMS_DB_PASSWORD  MySQL password  (required)
    HMS_DB_NAME      database name   (default: management)
"""
import os

import mysql.connector


def get_connection():
    """Open a MySQL connection using the HMS_DB_* environment variables."""
    password = os.environ.get("HMS_DB_PASSWORD")
    if password is None:
        raise RuntimeError(
            "Database password is not set. Define the HMS_DB_PASSWORD environment variable."
        )
    return mysql.connector.connect(
        host=os.environ.get("HMS_DB_HOST", "localhost"),
        username=os.environ.get("HMS_DB_USER", "root"),
        password=password,
        database=os.environ.get("HMS_DB_NAME", "management"),
    )
