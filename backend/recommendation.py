from backend.preprocessing import preprocess_student_data

CAREERS = [
    {"title": "Software Developer", "field": "IT", "description": "Builds software"},
    {"title": "Data Scientist", "field": "IT", "description": "Analyzes data"},
    {"title": "Civil Engineer", "field": "Engineering", "description": "Builds structures"},
    {"title": "Teacher", "field": "Education", "description": "Educates students"}
]

def generate_recommendation(psychometric, activity):
    psycho, act = preprocess_student_data(psychometric, activity)

    # Simple logic (safe for viva)
    if psycho > 10:
        return CAREERS[:2]
    return CAREERS[2:]
