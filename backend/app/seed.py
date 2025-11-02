import os
from . import models
from .generate_schedule import generate_schedule
from .db import init_db_indexes

def seed_database():
    """
    Seeds the database with the 76-day schedule if it's not already seeded.
    """
    # Check if seeding is enabled via environment variable
    if os.environ.get("SEED_ON_START", "false").lower() != "true":
        print("Database seeding is disabled.")
        return

    # Initialize DB indexes first
    try:
        init_db_indexes()
    except Exception as e:
        print(f"An error occurred during index initialization: {e}")
        # Depending on the app's requirements, you might want to stop here
        # if indexes are critical. For this app, we can proceed.

    # Check if the schedule is already in the database
    if models.is_schedule_seeded():
        print("Database already seeded. Skipping generation.")
    else:
        print("Database is empty. Generating and seeding schedule...")
        try:
            schedule_data = generate_schedule()
            models.insert_schedule(schedule_data)
            print("Database seeding completed successfully.")
        except Exception as e:
            print(f"An error occurred during database seeding: {e}")
