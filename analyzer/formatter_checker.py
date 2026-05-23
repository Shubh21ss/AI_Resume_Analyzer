
def formatting_score(text):
    score = 100

    if len(text) < 500:
        score -= 20

    if 'skills' not in text.lower():
        score -= 15

    if 'project' not in text.lower():
        score -= 15

    return max(score, 0)