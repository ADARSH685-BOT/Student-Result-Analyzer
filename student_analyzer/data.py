"""
data.py - Sample data and NumPy array initialization for Student Result Analyzer.
"""

import numpy as np

# Subject and student metadata
SUBJECTS = ["Math", "Science", "English", "History", "Computer"]

STUDENT_NAMES = ["Alice", "Bob", "Charlie", "Diana", "Evan"]

# Marks matrix: rows = students, columns = subjects
# Order: Math, Science, English, History, Computer
SAMPLE_MARKS = np.array([
    [88, 92, 75, 65, 95],   # Alice
    [55, 48, 62, 70, 58],   # Bob
    [72, 68, 80, 77, 85],   # Charlie
    [35, 42, 38, 55, 60],   # Diana
    [90, 85, 78, 82, 91],   # Evan
], dtype=float)


def get_initial_data():
    """
    Return a fresh copy of the initial student names list and marks array.

    Returns:
        tuple: (list of student name strings, 2D NumPy float array of marks)
    """
    return list(STUDENT_NAMES), SAMPLE_MARKS.copy()
