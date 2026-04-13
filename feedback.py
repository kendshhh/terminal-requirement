# Feedback generation based on precision score and individual metric values.
# Demonstrates: relational operators, if/elif/else, strings, functions.


def generate_feedback(precision_score):
    """
    Return a score-range feedback message based on the overall precision score.

    Score ranges:
        90 - 100  -> Excellent
        75 -  89  -> Good
        50 -  74  -> Needs improvement
         0 -  49  -> Retry
    """
    if precision_score >= 90:
        return "Excellent form! Outstanding performance."
    elif precision_score >= 75:
        return "Good technique. Keep practicing to reach the next level."
    elif precision_score >= 50:
        return "Needs improvement. Focus on your weaker areas."
    else:
        return "Retry this technique. More practice is required."


def generate_specific_feedback(accuracy, speed, balance):
    """
    Return a list of targeted improvement tips based on individual metric scores.
    A score below 70 in any metric triggers a specific tip.
    Demonstrates: lists, conditionals, logical operators.
    """
    tips = []
    if accuracy < 70:
        tips.append("Focus on accuracy — aim for precise, controlled movements.")
    if speed < 70:
        tips.append("Increase your speed — practice short repetitions to build muscle memory.")
    if balance < 70:
        tips.append("Improve your balance — strengthen your core and widen your stance.")
    if not tips:
        tips.append("All metrics are solid. Push for higher scores!")
    return tips
