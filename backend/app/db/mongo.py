
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables from backend/.env
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")

if not MONGODB_URI or not MONGODB_DATABASE:
    raise RuntimeError("MongoDB configuration is missing")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=10000
)

database = client[MONGODB_DATABASE]


def get_database():
    return database


def close_mongo_connection():
    client.close()
