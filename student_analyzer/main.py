"""
main.py - Entry point and interactive menu loop for Student Result Analyzer.

Run with:
    python main.py
"""

import sys
import numpy as np

from data import get_initial_data, SUBJECTS
import analyzer
import display


# ── input helpers ─────────────────────────────────────────────────────────────

def _get_menu_choice(prompt: str, valid: range) -> int:
    """
    Prompt the user for a menu choice and validate it.

    Args:
        prompt: The input prompt string.
        valid: A range of valid integer choices.

    Returns:
        Validated integer choice.
    """
    while True:
        try:
            choice = int(input(prompt).strip())
            if choice in valid:
                return choice
            display.show_error(f"Please enter a number between {valid.start} and {valid.stop - 1}.")
        except ValueError:
            display.show_error("Invalid input. Please enter a number.")


def _get_student_name(existing_names: list) -> str:
    """
    Prompt for a new student name, ensuring it is non-empty and not a duplicate.

    Args:
        existing_names: List of already-registered student names.

    Returns:
        Validated student name string.
    """
    while True:
        name = input("  Enter student name: ").strip()
        if not name:
            display.show_error("Name cannot be empty.")
        elif name.lower() in [n.lower() for n in existing_names]:
            display.show_error(f"'{name}' already exists. Please use a different name.")
        else:
            return name


def _get_marks_for_subjects(subjects: list) -> list:
    """
    Prompt the user to enter marks for each subject with validation (0–100).

    Args:
        subjects: List of subject name strings.

    Returns:
        List of validated float mark values.
    """
    marks = []
    print("  Enter marks for each subject (0 – 100):")
    for subject in subjects:
        while True:
            try:
                value = float(input(f"    {subject}: ").strip())
                if 0.0 <= value <= 100.0:
                    marks.append(value)
                    break
                else:
                    display.show_error("Marks must be between 0 and 100.")
            except ValueError:
                display.show_error("Invalid input. Please enter a numeric value.")
    return marks


# ── menu handlers ─────────────────────────────────────────────────────────────

def handle_view_all(names: list, marks: np.ndarray) -> None:
    """Display the full results table."""
    display.show_all_results(names, marks, SUBJECTS)


def handle_averages(names: list, marks: np.ndarray) -> None:
    """Calculate and display per-student averages."""
    averages = analyzer.get_averages(marks)
    display.show_averages(names, averages)


def handle_highest(marks: np.ndarray) -> None:
    """Calculate and display highest marks per subject."""
    highest = analyzer.get_highest_per_subject(marks)
    overall = analyzer.get_highest_overall(marks)
    display.show_highest_per_subject(SUBJECTS, highest)
    if overall is not None:
        display.show_info(f"Overall highest mark across all subjects: {overall:.0f}")


def handle_topper(names: list, marks: np.ndarray) -> None:
    """Identify and display the topper."""
    name, avg = analyzer.get_topper(names, marks)
    display.show_topper(name, avg)


def handle_pass_fail(marks: np.ndarray) -> None:
    """Calculate and display pass/fail statistics."""
    stats = analyzer.get_pass_fail_percentage(marks)
    display.show_pass_fail(stats)


def handle_add_student(names: list, marks: np.ndarray) -> tuple:
    """
    Interactively collect new student data and append it to the arrays.

    Args:
        names: Current list of student names.
        marks: Current 2D marks array.

    Returns:
        Tuple of (updated_names, updated_marks).
    """
    print("\n  ── Add New Student ──")
    name = _get_student_name(names)
    new_marks = _get_marks_for_subjects(SUBJECTS)

    try:
        updated_names, updated_marks = analyzer.add_student(names, marks, name, new_marks)
        display.show_add_student_success(name, new_marks, SUBJECTS)
        return updated_names, updated_marks
    except ValueError as exc:
        display.show_error(str(exc))
        return names, marks


# ── main loop ─────────────────────────────────────────────────────────────────

def main() -> None:
    """
    Main entry point. Loads initial data and runs the interactive menu loop
    until the user chooses to exit.
    """
    print("\n  Welcome to the Student Result Analyzer!")
    print("  Preloaded sample data is ready.\n")

    names, marks = get_initial_data()

    menu_range = range(1, 8)  # 1–7

    while True:
        display.show_menu()
        choice = _get_menu_choice("  Enter your choice (1-7): ", menu_range)

        if choice == 1:
            handle_view_all(names, marks)
        elif choice == 2:
            handle_averages(names, marks)
        elif choice == 3:
            handle_highest(marks)
        elif choice == 4:
            handle_topper(names, marks)
        elif choice == 5:
            handle_pass_fail(marks)
        elif choice == 6:
            names, marks = handle_add_student(names, marks)
        elif choice == 7:
            print("\n  Goodbye! 👋\n")
            sys.exit(0)


if __name__ == "__main__":
    main()
