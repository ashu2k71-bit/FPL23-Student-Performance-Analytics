
# FPL23: Student Performance Analytics

## Description
A Python program that analyzes student marks and attendance using Pandas.

## Passing Criteria
- Minimum 40 marks in every subject.
- Minimum 75 percent attendance.

## How to Run

```bash
pip install pandas
python main.py
```

## Sample Test Case 1: Pass and Fail

### Input
```text
4
Aman 80 90 70 90
Rohan 60 70 80 60
Neha 90 90 90 95
Karan 30 60 70 80
```

### Output
```text
Class Average: 72.50
Topper: Neha 90.00
Passed Students: 2
Failed Students: Rohan, Karan
```

## Sample Test Case 2: Topper Tie

### Input
```text
3
Rohan 90 80 70 85
Aman 80 90 70 90
Neha 60 70 80 80
```

### Output
```text
Class Average: 76.67
Topper: Rohan 80.00
Passed Students: 3
Failed Students: None
```

## Sample Test Case 3: Attendance Failure

### Input
```text
3
Aman 90 90 90 70
Neha 60 60 60 75
Karan 40 40 40 80
```

### Output
```text
Class Average: 73.33
Topper: Aman 90.00
Passed Students: 2
Failed Students: Aman
```

## Generated File
student_report.csv contains the student records, averages and results generated using Sample Test Case 1.
