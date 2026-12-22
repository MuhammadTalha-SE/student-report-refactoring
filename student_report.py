# Refactored code: same behaviour and same output as the legacy version.
# Refactorings applied: Extract Function, Replace Magic Number with Constant,
# Rename Variable.

PASS_MARK = 50           # change this one line to change the pass mark
MAX_TOTAL_MARKS = 300


def get_status(mark):
    return "Pass" if mark >= PASS_MARK else "Fail"


def print_student_report(student_name, mark1, mark2, mark3):
    marks = [mark1, mark2, mark3]
    total = sum(marks)
    percentage = total / MAX_TOTAL_MARKS * 100
    print("Name:", student_name)
    for subject_number, mark in enumerate(marks, start=1):
        print(f"Subject {subject_number}:", get_status(mark))
    print("Total:", total)
    print("Percentage:", percentage)


if __name__ == "__main__":
    # Simple tests for get_status()
    assert get_status(50) == "Pass"
    assert get_status(49) == "Fail"
    assert get_status(100) == "Pass"

    print_student_report("Ali", 60, 45, 90)
