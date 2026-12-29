import pandas as pd
import numpy as np


def clean_student_data(df, subjects):
    """Clean names, remove duplicates, and fix blank or invalid marks."""
    df = df.copy()

    # Clean student names (remove extra spaces, capitalize properly)
    df["Name"] = df["Name"].fillna("Unknown").astype(str).str.strip().str.title()

    # Remove duplicate rows
    duplicates_removed = int(df.duplicated().sum())
    df = df.drop_duplicates().reset_index(drop=True)

    # Make sure marks are numbers, then count original blank cells
    for subject in subjects:
        df[subject] = pd.to_numeric(df[subject], errors="coerce").astype(float)

    blank_count = int(df[subjects].isna().sum().sum())

    # Catch invalid marks (below 0 or above 100) and mark them blank (NaN)
    invalid_count = 0
    for subject in subjects:
        bad_marks = (df[subject] < 0) | (df[subject] > 100)
        invalid_count = invalid_count + int(bad_marks.sum())
        df.loc[bad_marks, subject] = np.nan

    # Replace all blank/invalid marks with 0
    df[subjects] = df[subjects].fillna(0)

    cleaning_summary = {
        "duplicates_removed": duplicates_removed,
        "blank_count": blank_count,
        "invalid_count": invalid_count,
    }

    return df, cleaning_summary