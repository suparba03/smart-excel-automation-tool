import pandas as pd
import numpy as np

data = {
    "Name": [
        "  rahul  ",   # extra spaces and lowercase
        "Priya",
        "Amit",
        "Sneha",
        "Priya",       # duplicate row
        "Rohan",       # blank mark in C++
        "Kiran",       # invalid marks: 115 and -5
    ],
    "Python": [85, 92, 45, 76, 92, 75, 115],
    "C++": [78, 88, 55, 82, 88, np.nan, 74],
    "DBMS": [90, 95, 40, 80, 95, 78, -5],
}

df = pd.DataFrame(data)
df.to_excel("input_files/students.xlsx", index=False)

print("Messy students.xlsx created successfully!")