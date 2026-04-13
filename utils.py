import os

# Base directory is the folder this script lives in.
# This ensures data files are always found relative to the project,
# regardless of which directory Python is launched from.
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILE_USERS      = os.path.join(_BASE_DIR, "users.txt")
FILE_PROGRESS   = os.path.join(_BASE_DIR, "progress.txt")
FILE_TECHNIQUES = os.path.join(_BASE_DIR, "techniques.txt")


def safe_int_input(prompt, min_val=0, max_val=100):
    """
    Prompt the user for an integer within [min_val, max_val].
    Keeps re-prompting on invalid or out-of-range input.
    Demonstrates: error handling (try/except), while loop, relational operators.
    """
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"  Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def validate_username(username):
    """
    Return True if username is non-empty and contains only
    letters, digits, or underscores.
    Demonstrates: strings, booleans, logical operators.
    """
    if not username or not username.strip():
        return False
    return all(c.isalnum() or c == "_" for c in username.strip())


def print_divider(char="=", width=40):
    """Print a decorative divider line."""
    print(char * width)


def print_header(title):
    """Print a formatted section header between two dividers."""
    print_divider()
    print(f"  {title}")
    print_divider()


def ensure_data_files_exist():
    """
    Create users.txt and progress.txt if they do not already exist.
    Called once at program startup.
    Demonstrates: file creation, os module, error handling (try/except),
                  booleans (os.path.exists returns bool), for loop.
    """
    files_to_create = [FILE_USERS, FILE_PROGRESS]  # list of file paths

    for filepath in files_to_create:
        file_exists = os.path.exists(filepath)  # Boolean — True if found
        if not file_exists:
            try:
                with open(filepath, "w") as f:
                    # Write a header comment so the file is not empty
                    name = os.path.basename(filepath)
                    f.write(f"# MotionGuard — {name}\n")
            except IOError as e:
                print(f"  Warning: Could not create {os.path.basename(filepath)}. ({e})")
