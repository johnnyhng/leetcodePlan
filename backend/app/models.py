from .db import schedules_collection, progress_collection
from bson import ObjectId

# Helper to convert MongoDB's ObjectId to a string
def serialize_doc(doc):
    if doc and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

# --- Schedule Collection Helpers ---

def get_full_schedule():
    """Retrieves the entire 76-day schedule."""
    schedule_cursor = schedules_collection.find({}, {"_id": 0}).sort("globalDay", 1)
    return list(schedule_cursor)

def is_schedule_seeded():
    """Checks if the schedule collection has any documents."""
    return schedules_collection.count_documents({}) > 0

def insert_schedule(schedule_data):
    """Inserts the generated schedule into the database."""
    if not schedule_data:
        return
    schedules_collection.insert_many(schedule_data)
    print(f"Successfully inserted {len(schedule_data)} schedule documents.")

def get_topics():
    """Gets a list of unique topics and their problem counts."""
    pipeline = [
        {"$group": {"_id": "$topic", "days": {"$sum": 1}}},
        {"$sort": {"_id": 1}}
    ]
    # This aggregation is not quite right for the final output,
    # but it's a start. We'll refine the topic list in the API logic.
    return list(schedules_collection.aggregate(pipeline))


# --- Progress Collection Helpers ---

def get_user_progress(user_id):
    """Retrieves a user's progress."""
    progress_doc = progress_collection.find_one({"userId": user_id}, {"_id": 0})
    return progress_doc if progress_doc else {"userId": user_id, "done": []}

def update_user_progress(user_id, progress_updates):
    """Updates or creates a user's progress document."""
    
    # Using $addToSet to avoid duplicate entries in the 'done' array
    # This requires restructuring the update logic slightly.
    # A more robust way is to pull the doc, update in Python, and push back.

    current_progress = get_user_progress(user_id)
    existing_done_set = { (item['globalDay'], item['problemId']) for item in current_progress.get('done', []) }

    for update in progress_updates:
        key = (update['globalDay'], update['problemId'])
        if key not in existing_done_set:
            current_progress.get('done', []).append(update)
            existing_done_set.add(key)

    result = progress_collection.update_one(
        {"userId": user_id},
        {"$set": {"done": current_progress.get('done', [])}},
        upsert=True
    )
    
    return result.modified_count > 0 or result.upserted_id is not None
