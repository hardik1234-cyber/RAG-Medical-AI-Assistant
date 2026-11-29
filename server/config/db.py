import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient


load_dotenv(Path(__file__).resolve().parents[1] / ".env")
MONGO_URI = os.getenv("MONGO_URI") or os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")

if not MONGO_URI or not DB_NAME:
    missing = [
        name
        for name, value in (
            ("MONGO_URI or MONGODB_URI", MONGO_URI),
            ("DB_NAME", DB_NAME),
        )
        if not value
    ]
    raise ValueError(
        f"Missing required environment variable(s): {', '.join(missing)}. "
        "Set them in server/.env; see the README."
    )

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
users_collection = db["users"]
