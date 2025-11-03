import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

MONGO_URL = os.environ.get("MONGO_URL", "mongodb://localhost:27017/leetcode")

try:
    client = MongoClient(MONGO_URL)
    # The ismaster command is cheap and does not require auth.
    client.admin.command('ismaster')
    print("MongoDB connection successful.")
except ConnectionFailure as e:
    print(f"Could not connect to MongoDB: {e}")
    # In a real app, you might want to handle this more gracefully
    client = None

if client:
    db = client.get_database() # The database name is part of the MONGO_URL
    schedules_collection = db.schedules
    progress_collection = db.progress
    notes_collection = db.notes
else:
    db = None
    schedules_collection = None
    progress_collection = None
    notes_collection = None

def init_db_indexes():
    """
    Initializes necessary indexes for the collections if they don't exist.
    """
    if schedules_collection is not None:
        schedules_collection.create_index("globalDay", unique=True)
        print("Index on schedules.globalDay created/ensured.")
    
    if progress_collection is not None:
        progress_collection.create_index("userId", unique=True)
        print("Index on progress.userId created/ensured.")

    if notes_collection is not None:
        notes_collection.create_index("day", unique=True)
        print("Index on notes.day created/ensured.")
