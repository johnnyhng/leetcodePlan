from .db import notes_collection

def get_note_by_day(day):
    """Retrieves a note for a specific day."""
    note = notes_collection.find_one({"day": day}, {"_id": 0})
    return note

def save_note(day, html_content):
    """Saves or updates a note for a specific day."""
    result = notes_collection.update_one(
        {"day": day},
        {"$set": {"html_content": html_content}},
        upsert=True
    )
    return result.modified_count > 0 or result.upserted_id is not None
