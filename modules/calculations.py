def assign_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def check_result(percentage):
    if percentage >= 50:
        return "Pass"
    else:
        return "Fail"


def process_student_results(df, subjects):
    """Calculate total, percentage, grade, result, and sort highest first."""
    df = df.copy()
    max_total = len(subjects) * 100

    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = (df["Total"] / max_total * 100).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    df["Result"] = df["Percentage"].apply(check_result)

    df = df.sort_values(by="Percentage", ascending=False).reset_index(drop=True)

    topper = df.iloc[0]
    summary = {
        "total_students": len(df),
        "topper_name": topper["Name"],
        "topper_percentage": topper["Percentage"],
        "passed": len(df[df["Result"] == "Pass"]),
        "failed": len(df[df["Result"] == "Fail"]),
    }

    return df, summary