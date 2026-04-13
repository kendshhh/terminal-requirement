from utils import safe_int_input, print_header, print_divider
from techniques import get_available_techniques
from feedback import generate_feedback, generate_specific_feedback
from user import get_personal_best

# Training module — handles technique selection, score input, and session display.
# Demonstrates: floats, arithmetic operators, functions, conditionals.


def get_performance_input():
    """
    Prompt the user to enter three performance metrics (0-100).
    Returns a tuple of (accuracy, speed, balance) as integers.
    Demonstrates: functions, error handling (via safe_int_input), integers.
    """
    print("\n  Enter your performance scores (0 - 100):")
    print("  Scoring Basis:")
    print("    90-100 = Excellent execution")
    print("    75-89  = Good execution")
    print("    50-74  = Needs improvement")
    print("    0-49   = Retry / incorrect execution")
    print("  Rating Guide:")
    print("    Accuracy -> Correct form, target, and movement control")
    print("    Speed    -> Fast and smooth execution without long pauses")
    print("    Balance  -> Stable stance and body control during movement")
    accuracy = safe_int_input("    Accuracy : ", min_val=0, max_val=100)
    speed    = safe_int_input("    Speed    : ", min_val=0, max_val=100)
    balance  = safe_int_input("    Balance  : ", min_val=0, max_val=100)
    return accuracy, speed, balance


def calculate_precision_score(accuracy, speed, balance):
    """
    Compute the average of the three performance metrics.
    Returns a float rounded to two decimal places.
    Demonstrates: floats, arithmetic operators (+, /).
    """
    return round((accuracy + speed + balance) / 3, 2)


def calculate_points(precision_score):
    """
    Convert a float precision score to integer points earned.
    Demonstrates: integers, type conversion.
    """
    return int(precision_score)


def _choose_technique(user_tier):
    """
    Display techniques available to the user and return their chosen dict.
    Demonstrates: lists, for loop, conditionals, error handling.
    """
    available = get_available_techniques(user_tier)

    print("\n  Available Techniques:")
    for i, tech in enumerate(available, start=1):
        print(f"    {i}. {tech['name']} [{tech['tier']}] — {tech['description']}")

    while True:
        try:
            choice = int(input("\n  Choose a technique (number): "))
            if 1 <= choice <= len(available):
                return available[choice - 1]
            else:
                print(f"  Please enter a number between 1 and {len(available)}.")
        except ValueError:
            print("  Invalid input. Please enter a number.")


def start_training_session(user_data):
    """
    Run a complete training session:
      1. User selects a technique.
      2. User enters accuracy, speed, and balance scores.
      3. Precision score and points are calculated.
      4. Results and feedback are displayed.

    Returns a dict with session results.
    Demonstrates: functions, floats, arithmetic, conditionals, loops (via helpers).
    """
    print_header("TRAINING SESSION")

    technique = _choose_technique(user_data["tier"])
    print(f"\n  Technique selected: {technique['name']}")

    # Retrieve personal best before score entry so the user knows the target.
    # Demonstrates: float data type, relational operator.
    previous_best = get_personal_best(user_data["username"])  # float
    if previous_best > 0.0:  # relational operator
        print(f"  Personal Best to beat: {previous_best}")
    else:
        print("  No personal best yet \u2014 this session will set your baseline!")

    accuracy, speed, balance = get_performance_input()

    precision_score = calculate_precision_score(accuracy, speed, balance)
    points_earned   = calculate_points(precision_score)

    # Display session results
    print()
    print_divider()
    print("  SESSION RESULTS")
    print_divider()
    print(f"  Technique       : {technique['name']}")
    print(f"  Accuracy        : {accuracy}")
    print(f"  Speed           : {speed}")
    print(f"  Balance         : {balance}")
    print_divider("-")
    print(f"  Precision Score : {precision_score}")
    print(f"  Points Earned   : {points_earned}")
    print_divider("-")
    print(f"  Feedback: {generate_feedback(precision_score)}")
    for tip in generate_specific_feedback(accuracy, speed, balance):
        print(f"    - {tip}")
    print_divider()

    # Personal best evaluation.
    # Demonstrates: float, relational operators, logical operators, arithmetic (-).
    is_new_best = precision_score > previous_best and previous_best > 0.0  # logical + relational
    if is_new_best:
        improvement = round(precision_score - previous_best, 2)  # float arithmetic
        print(f"  *** NEW PERSONAL BEST! Improved by {improvement} point(s)! ***")
    elif previous_best > 0.0:  # relational operator
        gap = round(previous_best - precision_score, 2)          # float arithmetic
        print(f"  Personal Best: {previous_best}  |  {gap} point(s) below your best.")
    else:
        print("  First session complete \u2014 this score is now your personal best!")
    print_divider()

    return {
        "technique":      technique["name"],
        "accuracy":       accuracy,
        "speed":          speed,
        "balance":        balance,
        "precision_score": precision_score,
        "points_earned":  points_earned,
    }
