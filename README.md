# Student Report – Refactoring Lab (Git and GitHub)

**Course:** Software Construction and Development (Lab)
**University:** CECOS University of IT and Emerging Sciences, Peshawar
**Student:** Muhammad Talha | **Reg. No.:** BSSE-1050

## About this task
This repository is for Lab Task 09 (Git and GitHub Basics). It uses
**Task 4 (Student Report)** from Lab Task 08, based on Martin Fowler's
*Refactoring*. The program prints the pass/fail status of three subjects and
the total and percentage of a student.

## Commit history
| Commit message | What it contains |
|---|---|
| `Legacy Code` | Original code with repeated if/else blocks, unclear names and magic numbers |
| `Refactored Code` | Cleaned-up code with the same output, plus this README |

Use `git log --oneline` or the GitHub commit history to compare both versions.

## About the code
`student_report.py` contains the code. The legacy version repeated the same
if/else block three times, used names such as `show`, `n`, `a`, `b`, `c`, `t`,
and used the numbers 50 and 300 directly.

Refactorings applied:
- **Extract Function:** `get_status(mark)` returns "Pass" or "Fail" in one place.
- **Replace Magic Number with Constant:** `PASS_MARK = 50` and `MAX_TOTAL_MARKS = 300`.
- **Rename Variable:** `show` became `print_student_report`, and `n, a, b, c, t` became meaningful names.

The pass mark can now be changed in one line (`PASS_MARK`) instead of three places.

## How to run
```
python student_report.py
```

## Expected output
```
Name: Ali
Subject 1: Pass
Subject 2: Fail
Subject 3: Pass
Total: 195
Percentage: 65.0
```
The output is exactly the same for the legacy and the refactored version.
