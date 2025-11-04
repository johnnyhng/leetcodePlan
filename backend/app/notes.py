import uuid
from .db import notes_collection

def get_note_by_day(day):
    """Retrieves a note for a specific day."""
    note = notes_collection.find_one({"day": day}, {"_id": 0})
    return note

def get_note_by_shared_id(shared_id):
    """Retrieves a note by its shared ID."""
    note = notes_collection.find_one({"shared_id": shared_id}, {"_id": 0})
    return note

def save_note(day, html_content=None, link=None):
    """Saves or updates a note for a specific day."""
    note = get_note_by_day(day)
    
    update_data = {}
    if html_content is not None:
        update_data["html_content"] = html_content
    if link is not None:
        update_data["link"] = link

    # Generate a shared_id if it doesn't exist
    if not note or "shared_id" not in note:
        shared_id = str(uuid.uuid4())
        update_data["shared_id"] = shared_id
    
    if not update_data: # Nothing to update
        return False

    result = notes_collection.update_one(
        {"day": day},
        {"$set": update_data},
        upsert=True
    )
    return result.modified_count > 0 or result.upserted_id is not None
