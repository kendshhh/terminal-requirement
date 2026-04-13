1
from utils import print_header, print_divider, ensure_data_files_exist
from user import register_user, login_user, update_user_progress, view_progress, view_leaderboard
from training import start_training_session
from techniques import get_techniques_by_tier, get_all_techniques, TIER_ORDER

# Main entry point — menu loops and module integration.
# Demonstrates: while loop, if/elif/else, functions, all required concepts
#               wired together.


def _show_all_techniques():
    """
    Display every technique in the library, grouped by tier.
    Demonstrates: for loop, lists, formatted printing.
    """
    print_header("TECHNIQUE LIBRARY")
    for tier in TIER_ORDER:
        print(f"\n  [{tier}]")
        for tech in get_techniques_by_tier(tier):
            print(f"    - {tech['name']:<14} : {tech['description']}")


def _technique_guide():
    """
    Display the Technique Guide — lets any user browse all techniques
    and read full details on a chosen technique.
    Demonstrates: while loop, for loop, lists, dictionaries, functions.
    """
    techniques = get_all_techniques()

    while True:
        print_header("TECHNIQUE GUIDE")
        print("  Browse a technique to see step-by-step instructions,")
        print("  best situations to use it, and important reminders.")
        print_divider()

        for index, tech in enumerate(techniques, start=1):
            print(
                f"  {index}. {tech['name']:<14}  "
                f"({tech['tier']:<8})  {tech['description']}"
            )

        print_divider()
        print("  0. Back to Main Menu")
        print_divider()

        choice = input("  Enter choice: ").strip()

        if choice == "0":
            break

        if not choice.isdigit() or not (1 <= int(choice) <= len(techniques)):
            print(f"  Invalid choice. Please enter a number between 0 and {len(techniques)}.")
            input("  Press Enter to continue...")
            continue

        selected = techniques[int(choice) - 1]

        print()
        print_divider()
        print(f"  {selected['name'].upper()}  |  Tier: {selected['tier']}")
        print_divider()

        print(f"  Description : {selected['description']}")
        print()

        print("  ABOUT THIS TECHNIQUE:")
        print(f"    {selected['theory']}")
        print()

        print("  STEP-BY-STEP INSTRUCTIONS:")
        for step_num, step in enumerate(selected['steps'], start=1):
            print(f"    Step {step_num}: {step}")
        print()

        print("  BEST USED WHEN:")
        print(f"    {selected['best_for']}")
        print()

        print("  IMPORTANT REMINDERS:")
        for reminder in selected['reminders']:
            print(f"    - {reminder}")

        print_divider()
        input("  Press Enter to continue...")


def _post_login_menu(user_data):
    """
    Display the training submenu after a successful login.
    Loops until the user chooses to log out.
    Returns the most recent user_data dict (reflects accumulated progress).
    Demonstrates: while loop, if/elif/else, functions.
    """
    while True:
        print()
        print_divider()
        print(
            f"  {user_data['username']}  |  "
            f"Tier: {user_data['tier']}  |  "
            f"Points: {user_data['points']}"
        )
        print_divider()
        print("  1. Start Training")
        print("  2. View Progress")
        print("  3. View Technique Library")
        print("  4. Technique Guide")
        print("  5. Logout")
        print_divider()

        choice = input("  Enter choice: ").strip()

        if choice == "1":
            result = start_training_session(user_data)
            user_data = update_user_progress(
                user_data,
                result["points_earned"],
                result["technique"],
                result["precision_score"],
            )
            print(f"\n  Total Points : {user_data['points']}  |  Tier : {user_data['tier']}")
            input("\n  Press Enter to continue...")

        elif choice == "2":
            view_progress(user_data)
            input("\n  Press Enter to continue...")

        elif choice == "3":
            _show_all_techniques()
            input("\n  Press Enter to continue...")

        elif choice == "4":
            _technique_guide()

        elif choice == "5":
            print(f"\n  Goodbye, {user_data['username']}! Keep training!")
            break

        else:
            print("  Invalid choice. Please enter 1, 2, 3, 4, or 5.")

    return user_data


def _main_menu():
    """
    Display and handle the main (pre-login) menu.
    Loops until the user selects Exit.
    Demonstrates: while loop, if/elif/else, functions, boolean data type.
    """
    while True:
        print_header("MOTIONGUARD")
        print("  Terminal-Based Self-Defense Training System")
        print_divider()
        print("  1. Register")
        print("  2. Login")
        print("  3. Leaderboard")
        print("  4. Technique Guide")
        print("  5. Exit")
        print_divider()

        choice = input("  Enter choice: ").strip()

        if choice == "1":
            register_user()
            input("\n  Press Enter to continue...")

        elif choice == "2":
            user_data = login_user()
            is_logged_in = user_data is not None  # Boolean — True when login succeeds
            if is_logged_in:
                _post_login_menu(user_data)
                is_logged_in = False  # Boolean reset after logout

        elif choice == "3":
            view_leaderboard()
            input("\n  Press Enter to continue...")

        elif choice == "4":
            _technique_guide()

        elif choice == "5":
            print("\n  Thank you for training with MotionGuard.")
            print("  Stay safe and keep practicing!")
            break

        else:
            print("  Invalid choice. Please enter 1, 2, 3, 4, or 5.")


def main():
    """Program entry point."""
    ensure_data_files_exist()  # Create data files if missing (file creation)
    _main_menu()


if __name__ == "__main__":
    main()
