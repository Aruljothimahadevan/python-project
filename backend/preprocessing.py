def preprocess_student_data(psychometric, activity):
    psycho_score = psychometric.count("Yes") * 10
    activity_score = sum(len(ans) for ans in activity) / 10
    return psycho_score, activity_score
