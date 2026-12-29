from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

first_names = [
    "Aarav", "Ananya", "Arjun", "Diya", "Ishaan", "Kavya", "Meera", "Neha",
    "Priya", "Rahul", "Riya", "Rohan", "Sanya", "Siddharth", "Tanvi", "Vikram",
]
last_names = [
    "Banerjee", "Chatterjee", "Das", "Ghosh", "Gupta", "Iyer", "Joshi",
    "Kapoor", "Mukherjee", "Nair", "Patel", "Roy", "Sen", "Sharma", "Verma",
]
subjects = ["Python", "C++", "DBMS", "Math", "OS"]

num_students = 500
names = [
    f"{rng.choice(first_names)} {rng.choice(last_names)}"
    for _ in range(num_students)
]
marks = rng.integers(25, 101, size=(num_students, len(subjects))).astype(float)

# Inject 10 blank marks
missing_positions = [
    (2, 0), (14, 2), (37, 1), (89, 4), (112, 3),
    (165, 0), (204, 2), (278, 1), (341, 4), (419, 3),
]
for r, c in missing_positions:
    marks[r, c] = np.nan

# Inject 5 out-of-range marks (< 0 or > 100)
invalid_positions = [
    (8, 0, 108.0),
    (55, 1, -5.0),
    (132, 2, 115.0),
    (240, 3, 102.0),
    (388, 4, -10.0),
]
for r, c, bad_val in invalid_positions:
    marks[r, c] = bad_val

# Inject extra spaces and lowercase on 4 names
for idx in (5, 61, 190, 305):
    names[idx] = f"  {names[idx].lower()}  "

df = pd.DataFrame({"Name": names})
for col_idx, subject in enumerate(subjects):
    df[subject] = marks[:, col_idx]

# Append 5 duplicate rows (505 total rows)
duplicates = df.iloc[[3, 17, 42, 120, 250]].copy()
df = pd.concat([df, duplicates], ignore_index=True)

output_path = Path("input_files") / "students_500.xlsx"
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_excel(output_path, index=False)

print(f"Created {output_path} | Rows: {len(df)}")
print("Injected: 5 duplicates, 10 blank cells, 5 invalid marks")