import os
from datetime import date

from utils import (
    FILE_USERS, FILE_PROGRESS,
    validate_username, safe_int_input, print_header, print_divider,
)

# User module — registration, login, progress tracking, and file persistence.
# Demonstrates: strings, integers, booleans, file handling, error handling,
#               functions, lists, loops.

# Points thresholds for tier progression.
# Checked in descending order — first match wins.
TIER_THRESHOLDS = [
    (1500, "Advanced"),
    (500,  "Amateur"),
    (0,    "Beginner"),
]


# ---------------------------------------------------------------------------
# Internal helpers — file I/O
# ---------------------------------------------------------------------------

def _read_users():
    """
    Read all user records from users.txt.
    Returns a list of user dicts.
    File format (CSV, one user per line):
        username,age,points,tier,completed_count
    Demonstrates: file handling, lists, error handling.
    """
    users = []
    if not os.path.exists(FILE_USERS):
        return users
    try:
        with open(FILE_USERS, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):  # skip blank and comment lines
                    continue
                parts = line.split(",")
                if len(parts) >= 5:
                    users.append({
                        "username":        parts[0],
                        "age":             int(parts[1]),
                        "points":          int(parts[2]),
                        "tier":            parts[3],
                        "completed_count": int(parts[4]),
                    })
    except (IOError, ValueError) as e:
        print(f"  Warning: Could not read user data. ({e})")
    return users


def _write_users(users):
    """
    Overwrite users.txt with the provided list of user dicts.
    Returns True on success, False on failure.
    Demonstrates: file handling, loops, error handling.
    """
    try:
        with open(FILE_USERS, "w") as f:
            for u in users:
                f.write(
                    f"{u['username']},{u['age']},{u['points']}"
                    f",{u['tier']},{u['completed_count']}\n"
                )
        return True
    except IOError as e:
        print(f"  Error: Could not save user data. ({e})")
        return False


def _determine_tier(points):
    """
    Return the tier name that corresponds to the given total points.
    Demonstrates: integers, conditionals, logical operators.
    """
    for threshold, tier in TIER_THRESHOLDS:
        if points >= threshold:
            return tier
    return "Beginner"


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------

def get_user_data(username):
    """
    Return the user dict for the given username, or None if not found.
    Demonstrates: strings, functions, loops, booleans.
    """
    users = _read_users()
    for u in users:
        if u["username"].lower() == username.lower():
            return u
    return None


def save_user_data(user_data):
    """
    Update the matching user record in users.txt with the provided dict.
    Returns True on success, False if the user was not found.
    Demonstrates: file handling, loops.
    """
    users = _read_users()
    for i, u in enumerate(users):
        if u["username"].lower() == user_data["username"].lower():
            users[i] = user_data
            return _write_users(users)
    return False


def register_user():
    """
    Prompt the user to create a new account and write it to users.txt.
    Validates username (format and uniqueness) and age.
    Returns True on success, False on failure.
    Demonstrates: strings, integers, booleans, file handling, error handling,
                  while loop, conditionals.
    """
    print_header("REGISTER")

    # --- Username validation loop ---
    while True:
        username = input("  Enter username (letters, numbers, underscores): ").strip()
        if not validate_username(username):
            print("  Invalid username. Use only letters, numbers, and underscores.")
            continue
        if get_user_data(username) is not None:
            print(f"  Username '{username}' is already taken. Try a different name.")
            continue
        break

    # --- Age input ---
    age = safe_int_input("  Enter your age: ", min_val=5, max_val=120)

    # --- Write new record to file ---
    try:
        with open(FILE_USERS, "a") as f:
            f.write(f"{username},{age},0,Beginner,0\n")
        print(f"\n  Account created! Welcome, {username}!")
        print("  Starting tier : Beginner")
        print("  Points        : 0")
        return True
    except IOError as e:
        print(f"  Error: Could not save your account. ({e})")
        return False


def login_user():
    """
    Prompt for a username and return the corresponding user dict.
    Returns None if the username does not exist.
    Demonstrates: strings, file handling, booleans.
    """
    print_header("LOGIN")
    username = input("  Enter username: ").strip()

    if not username:
        print("  Username cannot be empty.")
        return None

    user = get_user_data(username)
    if user is None:
        print(f"  User '{username}' not found. Please register first.")
        return None

    print(f"\n  Welcome back, {user['username']}!")
    print(f"  Points : {user['points']}  |  Tier : {user['tier']}")
    return user


def update_user_progress(user_data, points_earned, technique_name, precision_score):
    """
    Add earned points to the user's total, update their tier if a threshold
    is crossed, increment the completed session count, and persist changes.
    Also appends a session record to progress.txt.
    Returns the updated user dict.
    Demonstrates: integers, arithmetic operators, conditionals, file handling.
    """
    user_data["points"]          += points_earned
    user_data["completed_count"] += 1

    old_tier = user_data["tier"]
    new_tier = _determine_tier(user_data["points"])

    if new_tier != old_tier:
        user_data["tier"] = new_tier
        print(f"\n  *** TIER UNLOCKED! You have advanced to {new_tier}! ***")

    # Append session to progress history
    try:
        with open(FILE_PROGRESS, "a") as f:
            f.write(
                f"{user_data['username']},{technique_name},"
                f"{precision_score},{date.today()}\n"
            )
    except IOError as e:
        print(f"  Warning: Could not save session history. ({e})")

    save_user_data(user_data)
    return user_data


def view_progress(user_data):
    """
    Display a formatted progress report for the current user, including
    tier status, total points, and the last 5 training sessions.
    Demonstrates: formatted printing, file handling, lists, for loop.
    """
    print_header("YOUR PROGRESS")
    print(f"  Name             : {user_data['username']}")
    print(f"  Age              : {user_data['age']}")
    print(f"  Current Tier     : {user_data['tier']}")
    print(f"  Total Points     : {user_data['points']}")
    print(f"  Sessions Completed: {user_data['completed_count']}")

    # Show how many points until next tier
    if user_data["tier"] == "Beginner":
        remaining = 500 - user_data["points"]
        print(f"\n  {remaining} more point(s) to unlock Amateur tier.")
    elif user_data["tier"] == "Amateur":
        remaining = 1500 - user_data["points"]
        print(f"\n  {remaining} more point(s) to unlock Advanced tier.")
    else:
        print("\n  You have reached the highest tier: Advanced!")

    _show_recent_sessions(user_data["username"])


def _show_recent_sessions(username):
    """
    Read progress.txt and display the last 5 sessions for the given user.
    Demonstrates: file handling, lists, for loop, conditionals.
    """
    if not os.path.exists(FILE_PROGRESS):
        print("\n  No session history yet.")
        return

    try:
        sessions = []
        with open(FILE_PROGRESS, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) >= 4 and parts[0].lower() == username.lower():
                    sessions.append(parts)

        if not sessions:
            print("\n  No session history yet.")
            return

        print("\n  Recent Sessions (last 5):")
        print_divider("-", width=40)
        for session in sessions[-5:]:
            print(f"    {session[3]}  |  {session[1]:<14}  |  Score: {session[2]}")

        # Calculate average precision score across ALL recorded sessions.
        # Demonstrates: list, for loop, float, arithmetic operators (+, /).
        score_values = []  # list of float scores
        for s in sessions:
            score_values.append(float(s[2]))
        average_score = round(sum(score_values) / len(score_values), 2)
        print(f"\n  Average Precision Score (all sessions): {average_score}")

    except IOError as e:
        print(f"  Warning: Could not read session history. ({e})")


def get_personal_best(username):
    """
    Read progress.txt and return the highest precision score ever recorded
    for the given user.
    Returns a float; returns 0.0 when no prior sessions exist.
    Demonstrates: file handling, floats, relational operators, for loop.
    """
    best_score = 0.0  # float — initialised to zero when no sessions found
    if not os.path.exists(FILE_PROGRESS):
        return best_score
    try:
        with open(FILE_PROGRESS, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split(",")
                if len(parts) >= 3 and parts[0].lower() == username.lower():
                    score = float(parts[2])       # float conversion
                    if score > best_score:        # relational operator — keep highest
                        best_score = score
    except (IOError, ValueError) as e:
        print(f"  Warning: Could not read personal best. ({e})")
    return best_score


def view_leaderboard():
    """
    Read all user records, rank them by total points, and display the top 5.
    Demonstrates: file handling, lists (sort + slice), for loop,
                  arithmetic operators, relational operators, formatted printing.
    """
    print_header("LEADERBOARD  -  TOP TRAINERS")
    users = _read_users()  # list of user dicts — file handling

    if not users:
        print("  No users registered yet. Be the first to train!")
        return

    # Sort the list of dicts by 'points' descending — list sorting demonstration.
    sorted_users = sorted(users, key=lambda u: u["points"], reverse=True)
    top_users = sorted_users[:5]   # list slicing — at most 5 entries shown

    # Aggregate statistics — demonstrates arithmetic operators.
    total_users    = len(users)                                 # integer
    total_sessions = sum(u["completed_count"] for u in users)  # arithmetic: sum
    total_points   = sum(u["points"] for u in users)           # arithmetic: sum

    print(f"  {'Rank':<5} {'Username':<15} {'Tier':<10} {'Points':<8} Sessions")
    print_divider("-", width=50)

    for rank, user in enumerate(top_users, start=1):  # for loop + enumerate
        leader_tag = "  <-- Leader" if rank == 1 and user["points"] > 0 else ""
        print(
            f"  {rank:<5} {user['username']:<15} {user['tier']:<10} "
            f"{user['points']:<8} {user['completed_count']}{leader_tag}"
        )

    print_divider("-", width=50)
    print(f"  Registered Users  : {total_users}")
    print(f"  Total Sessions    : {total_sessions}")
    print(f"  Total Points Ever : {total_points}")
