"""
display.py - All print/formatting functions for Student Result Analyzer.

Tries to use the 'tabulate' library for pretty tables; falls back to
plain string formatting if tabulate is not installed.
"""

import numpy as np

try:
    from tabulate import tabulate
    _TABULATE_AVAILABLE = True
except ImportError:
    _TABULATE_AVAILABLE = False


# ── helpers ──────────────────────────────────────────────────────────────────

def _build_table(headers: list, rows: list) -> str:
    """
    Build a formatted table string.

    Uses tabulate when available, otherwise falls back to fixed-width
    column formatting.

    Args:
        headers: List of column header strings.
        rows: List of row lists (each inner list matches headers length).

    Returns:
        Formatted table as a string.
    """
    if _TABULATE_AVAILABLE:
        return tabulate(rows, headers=headers, tablefmt="rounded_outline",
                        floatfmt=".2f")

    # Manual fallback formatter
    all_rows = [headers] + [[str(c) for c in row] for row in rows]
    col_widths = [max(len(str(r[i])) for r in all_rows) for i in range(len(headers))]

    def fmt_row(row):
        return "  ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row))

    separator = "  ".join("-" * w for w in col_widths)
    lines = [fmt_row(headers), separator]
    for row in rows[0:]:
        lines.append(fmt_row(row))
    return "\n".join(lines)


def _section(title: str) -> None:
    """Print a section header with surrounding lines."""
    width = 60
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width)


# ── public display functions ──────────────────────────────────────────────────

def show_menu() -> None:
    """Print the main interactive menu."""
    print("\n" + "─" * 40)
    print("     === Student Result Analyzer ===")
    print("─" * 40)
    print("  1. View All Results")
    print("  2. Show Averages")
    print("  3. Show Highest Marks (per subject)")
    print("  4. Show Topper")
    print("  5. Show Pass/Fail Percentage")
    print("  6. Add New Student")
    print("  7. Exit")
    print("─" * 40)


def show_all_results(names: list, marks: np.ndarray, subjects: list) -> None:
    """
    Display the full marks table with student names and subject headers.

    Args:
        names: List of student name strings.
        marks: 2D NumPy array of shape (n_students, n_subjects).
        subjects: List of subject name strings.
    """
    _section("All Student Results")

    if marks.size == 0:
        print("  No student data available.")
        return

    headers = ["Student"] + subjects
    rows = []
    for i, name in enumerate(names):
        row = [name] + [f"{m:.0f}" for m in marks[i]]
        rows.append(row)

    print(_build_table(headers, rows))


def show_averages(names: list, averages: np.ndarray) -> None:
    """
    Display each student's average marks.

    Args:
        names: List of student name strings.
        averages: 1D NumPy array of average marks per student.
    """
    _section("Student Averages")

    if averages.size == 0:
        print("  No data to display.")
        return

    headers = ["Student", "Average Marks"]
    rows = [[name, f"{avg:.2f}"] for name, avg in zip(names, averages)]
    print(_build_table(headers, rows))


def show_highest_per_subject(subjects: list, highest: np.ndarray) -> None:
    """
    Display the highest mark recorded in each subject.

    Args:
        subjects: List of subject name strings.
        highest: 1D NumPy array of highest marks per subject.
    """
    _section("Highest Marks Per Subject")

    if highest.size == 0:
        print("  No data to display.")
        return

    headers = ["Subject", "Highest Mark"]
    rows = [[subj, f"{h:.0f}"] for subj, h in zip(subjects, highest)]
    print(_build_table(headers, rows))


def show_topper(name: str, average: float) -> None:
    """
    Display the topper's name and their average marks.

    Args:
        name: Topper's name string, or None if no data.
        average: Topper's average mark as float, or None if no data.
    """
    _section("Topper")

    if name is None:
        print("  No data to determine topper.")
        return

    print(f"  🏆  Topper : {name}")
    print(f"      Average : {average:.2f} marks")


def show_pass_fail(stats: dict) -> None:
    """
    Display pass/fail statistics.

    Args:
        stats: Dictionary returned by analyzer.get_pass_fail_percentage().
    """
    _section("Pass / Fail Statistics")

    if stats["total"] == 0:
        print("  No student data available.")
        return

    print(f"  Total Students  : {stats['total']}")
    print(f"  Passed (all)    : {stats['pass_count']}  ({stats['pass_percent']}%)")
    print(f"  Failed (≥1 sub) : {stats['fail_count']}  ({stats['fail_percent']}%)")

    # Edge-case callout
    if stats["pass_count"] == 0:
        print("\n  ⚠  No student passed all subjects this term.")
    elif stats["fail_count"] == 0:
        print("\n  ✅  All students passed every subject!")


def show_add_student_success(name: str, marks: list, subjects: list) -> None:
    """
    Confirm that a new student was added successfully.

    Args:
        name: The newly added student's name.
        marks: List of mark values entered.
        subjects: List of subject name strings.
    """
    _section(f"Student Added: {name}")
    headers = ["Subject", "Marks"]
    rows = [[subj, f"{m:.0f}"] for subj, m in zip(subjects, marks)]
    print(_build_table(headers, rows))
    print(f"\n  ✅  {name} has been added successfully.")


def show_error(message: str) -> None:
    """
    Print a formatted error message.

    Args:
        message: Error description string.
    """
    print(f"\n  ❌  Error: {message}")


def show_info(message: str) -> None:
    """
    Print a formatted informational message.

    Args:
        message: Info string to display.
    """
    print(f"\n  ℹ  {message}")
