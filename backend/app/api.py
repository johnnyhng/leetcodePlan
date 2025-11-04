from flask import Blueprint, jsonify, request
from . import models
from . import notes as notes_model
from .data.pools import TOPIC_POOLS

api_bp = Blueprint('api', __name__)

@api_bp.route("/healthz", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "ok"}), 200

@api_bp.route("/schedule", methods=["GET"])
def get_schedule():
    """Returns the full 76-day study schedule."""
    schedule = models.get_full_schedule()
    if not schedule:
        return jsonify({"error": "Schedule not found or not seeded yet."}), 404
    return jsonify(schedule)

@api_bp.route("/topics", methods=["GET"])
def get_topics():
    """Returns a list of topics with their day counts."""
    # The TOPIC_POOLS is the source of truth for topic metadata
    topics_list = [
        {"topic": t["topic"], "days": t["days"], "problemCount": len(t["problems"])}
        for t in TOPIC_POOLS
    ]
    return jsonify(topics_list)

@api_bp.route("/progress", methods=["GET"])
def get_progress():
    """
    Gets progress for a given user.
    Expects a userId query parameter (e.g., /api/progress?userId=local)
    """
    user_id = request.args.get("userId")
    if not user_id:
        return jsonify({"error": "userId parameter is required"}), 400
    
    progress = models.get_user_progress(user_id)
    return jsonify(progress)

@api_bp.route("/progress", methods=["POST"])
def save_progress():
    """
    Saves or updates a user's progress.
    Expects JSON body: { "userId": "local", "done": [{ "globalDay": 1, "problemId": 26 }] }
    """
    data = request.get_json()
    if not data or "userId" not in data or "done" not in data:
        return jsonify({"error": "Invalid request body"}), 400

    user_id = data["userId"]
    done_updates = data["done"]

    if not isinstance(done_updates, list):
        return jsonify({"error": "'done' must be an array"}), 400

    success = models.update_user_progress(user_id, done_updates)

    if success:
        return jsonify({"status": "success"}), 200
    else:
        # This case is unlikely with upsert=True, but good practice
        return jsonify({"error": "Failed to update progress"}), 500

@api_bp.route("/notes/<int:day>", methods=["GET"])
def get_note(day):
    """Gets a note for a specific day."""
    note = notes_model.get_note_by_day(day)
    if not note:
        return jsonify({"error": "Note not found"}), 404
    return jsonify(note)

@api_bp.route("/notes/shared/<string:shared_id>", methods=["GET"])
def get_shared_note(shared_id):
    """Gets a note by its shared ID."""
    note = notes_model.get_note_by_shared_id(shared_id)
    if not note:
        return jsonify({"error": "Note not found"}), 404
    return jsonify(note)

@api_bp.route("/notes", methods=["POST"])
def save_note():
    """
    Saves or updates a note.
    Expects JSON body: { "day": 1, "html_content": "<h1>Hello</h1>", "link": "http://example.com" }
    """
    data = request.get_json()
    if not data or "day" not in data:
        return jsonify({"error": "Invalid request body, 'day' is required"}), 400

    if "html_content" not in data and "link" not in data:
        return jsonify({"error": "Invalid request body, 'html_content' or 'link' is required"}), 400

    day = data["day"]
    html_content = data.get("html_content")
    link = data.get("link")

    success = notes_model.save_note(day, html_content, link)

    if success:
        return jsonify({"status": "success"}), 200
    else:
        return jsonify({"error": "Failed to save note"}), 500
