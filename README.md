MotionGuard: Terminal-Based Self-Defense Training System
=========================================================

PROJECT TITLE
-------------
MotionGuard: Terminal-Based Self-Defense Training System

GROUP MEMBERS
-------------
- [Member 1]
- [Member 2]
- [Member 3] (optional)
- [Member 4] (optional)

A terminal-based Python project inspired by the MotionGuard thesis —
a gamified self-defense training system that uses predefined techniques,
precision scoring, real-time feedback, and tier-based progression.


HOW TO RUN
----------
Requirements: Python 3.9 or newer

    python main.py

No external libraries are needed. All modules use Python's standard library only.


FILE STRUCTURE
--------------
motionguard/
  main.py          — Entry point; main and post-login menu loops
  user.py          — Registration, login, progress tracking, file persistence
  techniques.py    — Predefined technique library (Beginner / Amateur / Advanced)
  training.py      — Training session flow and precision score calculation
  feedback.py      — Feedback and improvement tips based on session scores
  utils.py         — Shared helpers: input validation, file paths, display
  users.txt        — Saved user accounts (auto-managed)
  progress.txt     — Training session history (auto-managed)
  techniques.txt   — Technique reference list (CSV format)
  README.md        — This file


BRIEF DESCRIPTION OF THE SYSTEM
-------------------------------
MotionGuard is a Python terminal training program that helps users practice
self-defense techniques, self-rate performance, and track growth over time.
The system provides guided technique information, scoring feedback, and
tier-based progression with persistent user records.


OBJECTIVES OF THE PROJECT
-------------------------
1. Simulate structured self-defense practice in a terminal environment.
2. Evaluate user performance through Accuracy, Speed, and Balance metrics.
3. Provide actionable feedback and progress tracking after each session.
4. Demonstrate required core Python programming concepts in one coherent system.


FEATURES AND FUNCTIONALITIES
----------------------------
1. Register — Create a new trainee account (username + age)
2. Login — Access account-specific training and progress
3. Start Training — Choose a technique and submit performance scores
4. Scoring Basis Guide — Built-in reference for 0 to 100 self-rating
5. View Progress — Tier, points, session count, recent sessions, averages
6. Technique Library — Quick list of techniques by tier
7. Technique Guide — Full technique details, steps, best situations, reminders
8. Leaderboard — Top users by points and system-wide summary statistics
9. Tier Progression — Beginner to Amateur to Advanced unlocking system
10. Persistent Storage — Data saved in text files between runs


MENU FLOW
---------
  ===== MOTIONGUARD =====
  1. Register
  2. Login
  3. Leaderboard
  4. Technique Guide
  5. Exit

  After login:
  1. Start Training
  2. View Progress
  3. View Technique Library
  4. Technique Guide
  5. Logout


SCORING FORMULA
---------------
  precision_score = (accuracy + speed + balance) / 3

  90-100  →  Excellent form
  75-89   →  Good technique
  50-74   →  Needs improvement
   0-49   →  Retry this technique

  Points earned per session = floor(precision_score)


TIER PROGRESSION
----------------
  Beginner  →  default (0 points)
  Amateur   →  unlocked at 500 points
  Advanced  →  unlocked at 1500 points

  Higher tiers unlock additional techniques in training.


PROGRAMMING CONCEPTS APPLIED
----------------------------
  Data types      — int (age, points), float (precision score), str (username,
                    feedback), bool (login state, validation results)
  Operators       — arithmetic (+, /, int()), relational (<, >=, ==),
                    logical (and, or, not)
  Loops           — while (menu loops, input retry), for (technique lists,
                    session history, user records)
  Functions       — all logic organized into named functions across 6 modules
  Lists           — technique library, session history, feedback tips
  File handling   — read/write/append to users.txt and progress.txt
  Error handling  — try/except on all file I/O and numeric input;
                    user-friendly messages instead of raw exceptions


EXPLANATION OF FILE HANDLING USED
---------------------------------
1. File creation: missing data files are created at startup.
2. Reading files: user and progress records are read for login, reports,
   personal best computation, and leaderboard ranking.
3. Writing/updating files: account registration writes to users.txt,
   progress updates overwrite user records and append new training sessions.


EXPLANATION OF ERROR HANDLING IMPLEMENTED
-----------------------------------------
1. Input validation loops prevent invalid menu choices and score values.
2. Numeric entry uses guarded conversion with try/except to avoid crashes.
3. File operations use try/except (IOError/ValueError) with clear warnings.
4. Username and age validation prevents invalid or duplicate user records.


THESIS CONNECTION
-----------------
This project simulates the core logic of the MotionGuard thesis:

  Thesis feature          Terminal implementation
  ─────────────────────   ──────────────────────────────────────────────
  Predefined techniques   Hardcoded library in techniques.py (7 moves)
  Precision score         Computed as average of 3 performance metrics
  Real-time feedback      Generated per session in feedback.py
  Rewards system          Points earned after every completed session
  Tier-based progression  Beginner → Amateur → Advanced via point thresholds
  Individual sessions     Each login-training cycle is a standalone session
  Data persistence        users.txt and progress.txt store all user data


PRESENTATION CHECKLIST (FOR DEMO DAY)
-------------------------------------
1. Introduce project title and purpose.
2. Show register and login flow.
3. Demonstrate training session and scoring basis.
4. Enter an invalid value (e.g., 330 balance) to show input validation.
5. Show progress tracking, personal best, and tier advancement logic.
6. Show technique guide from both main menu and logged-in menu.
7. Show leaderboard and persistent records in text files.
8. Explain required Python concepts used in each module.
