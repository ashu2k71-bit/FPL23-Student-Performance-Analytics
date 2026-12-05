import pandas as pd

n = int(input())
records = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()
    records.append([
        name, int(m1), int(m2), int(m3), int(attendance)
    ])

df = pd.DataFrame(records, columns=[
    "Name", "Mark1", "Mark2", "Mark3", "Attendance"
])

subjects = ["Mark1", "Mark2", "Mark3"]

df["Average"] = df[subjects].mean(axis=1)

passed = (df[subjects] >= 40).all(axis=1) & (
    df["Attendance"] >= 75
)

df["Result"] = passed.map({True: "Pass", False: "Fail"})

class_average = df["Average"].mean()
topper = df.loc[df["Average"].idxmax()]

failed = df.loc[~passed, "Name"].tolist()

print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper['Name']} {topper['Average']:.2f}")
print("Passed Students:", passed.sum())
print("Failed Students:", ", ".join(failed) if failed else "None")

df.to_csv("student_report.csv", index=False, float_format="%.2f")
