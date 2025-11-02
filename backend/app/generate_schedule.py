import random
from .data.pools import TOPIC_POOLS

DIFFICULTY_PATTERN = [
    ("Easy", "Easy"),
    ("Easy", "Medium"),
    ("Easy", "Medium"),
    ("Medium", "Medium"),
    ("Medium", "Hard"),
    ("Easy", "Hard"),
    ("Medium", "Medium"),
    ("Medium", "Medium"),
    ("Medium", "Hard"),
    ("Easy", "Hard"),
]

DIFFICULTY_RANK = {"Easy": 0, "Medium": 1, "Hard": 2}

def get_problem_by_difficulty(pool, difficulty, used_ids, topic_name):
    """Finds an unused problem of a specific difficulty."""
    for problem in pool:
        if problem["difficulty"] == difficulty and problem["id"] not in used_ids:
            return problem
    # If no unused problem is found, try borrowing from the spare pool for this topic
    for topic_data in TOPIC_POOLS:
        if topic_data["topic"] == topic_name and "spare" in topic_data:
            for spare_problem in topic_data["spare"]:
                if spare_problem["difficulty"] == difficulty and spare_problem["id"] not in used_ids:
                    return spare_problem
    # As a last resort, reuse a problem of the correct difficulty from the main pool
    for problem in pool:
        if problem["difficulty"] == difficulty:
            return problem
    return None

def find_follow_up(pool, first_problem, difficulty, used_ids):
    """Tries to find a follow-up problem."""
    # Look for explicit "follow-up" tag
    for problem in pool:
        if (problem["difficulty"] == difficulty and 
            problem["id"] not in used_ids and 
            "tags" in problem and "follow-up" in problem["tags"]):
            # A simple heuristic: check if the title is related, not perfect but helps
            first_title_words = set(first_problem["title"].lower().split())
            second_title_words = set(problem["title"].lower().split())
            if len(first_title_words.intersection(second_title_words)) > 1:
                return problem

    # If no explicit follow-up, return a regular problem
    return get_problem_by_difficulty(pool, difficulty, used_ids, "")


def generate_schedule():
    """
    Generates a deterministic 76-day LeetCode study schedule.
    """
    schedule = []
    global_day = 1

    for topic_data in TOPIC_POOLS:
        topic_name = topic_data["topic"]
        topic_days = topic_data["days"]
        
        # Sort problems deterministically: by difficulty, then by ID
        problem_pool = sorted(
            topic_data["problems"], 
            key=lambda p: (DIFFICULTY_RANK[p["difficulty"]], p["id"])
        )
        
        used_ids_in_topic = set()

        for topic_day in range(1, topic_days + 1):
            pattern_index = (topic_day - 1) % len(DIFFICULTY_PATTERN)
            d1, d2 = DIFFICULTY_PATTERN[pattern_index]
            
            day_problems = []
            
            # Special handling for follow-up days
            is_follow_up_day = topic_day in [2, 5]

            if is_follow_up_day:
                p1 = get_problem_by_difficulty(problem_pool, d1, used_ids_in_topic, topic_name)
                if p1:
                    day_problems.append(p1)
                    used_ids_in_topic.add(p1["id"])
                    
                    p2 = find_follow_up(problem_pool, p1, d2, used_ids_in_topic)
                    if p2:
                        day_problems.append(p2)
                        used_ids_in_topic.add(p2["id"])
                    else: # Fallback if no follow-up found
                        p2_fallback = get_problem_by_difficulty(problem_pool, d2, used_ids_in_topic, topic_name)
                        if p2_fallback:
                            day_problems.append(p2_fallback)
                            used_ids_in_topic.add(p2_fallback["id"])

            else: # Regular day
                p1 = get_problem_by_difficulty(problem_pool, d1, used_ids_in_topic, topic_name)
                if p1:
                    day_problems.append(p1)
                    used_ids_in_topic.add(p1["id"])

                p2 = get_problem_by_difficulty(problem_pool, d2, used_ids_in_topic, topic_name)
                if p2:
                    day_problems.append(p2)
                    used_ids_in_topic.add(p2["id"])

            # Ensure we always have 2 problems, even if it means reusing
            while len(day_problems) < 2:
                if len(day_problems) == 0:
                    p = get_problem_by_difficulty(problem_pool, d1, set(), topic_name) # allow reuse
                else:
                    p = get_problem_by_difficulty(problem_pool, d2, set(), topic_name) # allow reuse
                if p:
                    day_problems.append(p)
                else: # Absolute fallback
                    day_problems.append({"id": 0, "title": "Error: No problem found", "difficulty": "Easy", "url": ""})


            day_entry = {
                "globalDay": global_day,
                "topic": topic_name,
                "topicDay": topic_day,
                "problems": [
                    {
                        "id": p["id"],
                        "title": p["title"],
                        "difficulty": p["difficulty"],
                        "url": p["url"],
                        "tags": p.get("tags", [])
                    } for p in day_problems
                ]
            }
            schedule.append(day_entry)
            global_day += 1
            
    return schedule

if __name__ == '__main__':
    # For testing purposes
    generated_plan = generate_schedule()
    print(f"Generated {len(generated_plan)} days of problems.")
    for day in generated_plan[:5]: # Print first 5 days
        print(f"Day {day['globalDay']} ({day['topic']} D{day['topicDay']}):")
        for p in day['problems']:
            print(f"  - [{p['difficulty']}] {p['title']} (ID: {p['id']})")
