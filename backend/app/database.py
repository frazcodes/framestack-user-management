from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models import User
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = "user_management"

async def init_db():
    try:
        print(f"Connecting to MongoDB...")
        client = AsyncIOMotorClient(MONGO_URL, serverSelectionTimeoutMS=5000)
        # Test connection
        await client.admin.command('ping')
        print("MongoDB connected successfully!")
        await init_beanie(database=client[DB_NAME], document_models=[User])
        print(f"Beanie initialized with database: {DB_NAME}")
        return client
    except Exception as e:
        print(f"MongoDB connection error: {e}")
        raise
