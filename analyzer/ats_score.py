def calculate_ats_score(skill_match_percent,
                        grammar_score,
                        formatting_score,
                        experience_score,
                        education_score):

    score = (
        skill_match_percent * 0.60 +
        grammar_score * 0.10 +
        formatting_score * 0.10 +
        experience_score * 0.15 +
        education_score * 0.05
    )

    return round(score, 2)