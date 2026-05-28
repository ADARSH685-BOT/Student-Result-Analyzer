"""
analyzer.py - All calculation functions for Student Result Analyzer.

Uses NumPy operations exclusively for statistical computations.
"""

import numpy as np


def get_averages(marks: np.ndarray) -> np.ndarray:
    """
    Calculate the average marks for each student across all subjects.

    Args:
        marks: 2D NumPy array of shape (n_students, n_subjects).

    Returns:
        1D NumPy array of average marks per student.
        Returns empty array if marks is empty.
    """
    if marks.size == 0:
        return np.array([])
    return np.mean(marks, axis=1)


def get_highest_per_subject(marks: np.ndarray) -> np.ndarray:
    """
    Find the highest mark in each subject across all students.

    Args:
        marks: 2D NumPy array of shape (n_students, n_subjects).

    Returns:
        1D NumPy array of highest marks per subject.
        Returns empty array if marks is empty.
    """
    if marks.size == 0:
        return np.array([])
    return np.max(marks, axis=0)


def get_highest_overall(marks: np.ndarray) -> float:
    """
    Find the single highest mark across all students and subjects.

    Args:
        marks: 2D NumPy array of shape (n_students, n_subjects).

    Returns:
        The maximum mark as a float, or None if marks is empty.
    """
    if marks.size == 0:
        return None
    return float(np.max(marks))


def get_topper(names: list, marks: np.ndarray) -> tuple:
    """
    Identify the student with the highest average marks.

    Args:
        names: List of student name strings.
        marks: 2D NumPy array of shape (n_students, n_subjects).

    Returns:
        Tuple of (topper_name: str, topper_average: float).
        Returns (None, None) if data is empty.
    """
    if marks.size == 0 or len(names) == 0:
        return None, None
    averages = get_averages(marks)
    topper_idx = int(np.argmax(averages))
    return names[topper_idx], float(averages[topper_idx])


def get_pass_fail_percentage(marks: np.ndarray, pass_threshold: float = 40.0) -> dict:
    """
    Calculate pass/fail statistics based on a per-subject pass threshold.

    A student passes if they score >= pass_threshold in ALL subjects.
    A student fails if they score < pass_threshold in at least one subject.

    Args:
        marks: 2D NumPy array of shape (n_students, n_subjects).
        pass_threshold: Minimum marks required to pass each subject (default 40).

    Returns:
        Dictionary with keys:
            'pass_count'    - number of students who passed all subjects
            'fail_count'    - number of students who failed at least one subject
            'pass_percent'  - percentage of students who passed all subjects
            'fail_percent'  - percentage of students who failed at least one subject
            'total'         - total number of students
        Returns all zeros if marks is empty.
    """
    empty_result = {
        "pass_count": 0,
        "fail_count": 0,
        "pass_percent": 0.0,
        "fail_percent": 0.0,
        "total": 0,
    }

    if marks.size == 0:
        return empty_result

    total = marks.shape[0]
    # Boolean mask: True where student passed every subject
    passed_all = np.all(marks >= pass_threshold, axis=1)
    pass_count = int(np.sum(passed_all))
    fail_count = total - pass_count

    return {
        "pass_count": pass_count,
        "fail_count": fail_count,
        "pass_percent": round((pass_count / total) * 100, 2),
        "fail_percent": round((fail_count / total) * 100, 2),
        "total": total,
    }


def add_student(names: list, marks: np.ndarray, new_name: str, new_marks: list) -> tuple:
    """
    Append a new student's name and marks to the existing data structures.

    Args:
        names: Existing list of student name strings.
        marks: Existing 2D NumPy array of shape (n_students, n_subjects).
        new_name: Name of the new student.
        new_marks: List of mark values (one per subject).

    Returns:
        Tuple of (updated_names: list, updated_marks: np.ndarray).

    Raises:
        ValueError: If the number of marks doesn't match the number of subjects.
    """
    if marks.size > 0 and len(new_marks) != marks.shape[1]:
        raise ValueError(
            f"Expected {marks.shape[1]} marks, got {len(new_marks)}."
        )

    new_row = np.array(new_marks, dtype=float).reshape(1, -1)

    if marks.size == 0:
        updated_marks = new_row
    else:
        updated_marks = np.vstack([marks, new_row])

    updated_names = names + [new_name]
    return updated_names, updated_marks
