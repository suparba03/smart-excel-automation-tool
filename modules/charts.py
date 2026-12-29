from pathlib import Path
import matplotlib

# Render charts silently to image files (avoids popup window clashes with Tkinter later)
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def create_charts(df, subjects, result_summary, output_dir="assets"):
    """Generate 3 PNG charts and return their file paths."""
    output_folder = Path(output_dir)
    output_folder.mkdir(parents=True, exist_ok=True)

    chart_paths = []

    # --- Chart 1: Student Percentages (Bar Chart, top 10 so big files stay readable) ---
    plot_df = df.head(10)
    names = plot_df["Name"].tolist()
    percentages = plot_df["Percentage"].tolist()
    bar_colors = ["#2E8B57" if res == "Pass" else "#D9534F" for res in plot_df["Result"]]

    plt.figure(figsize=(8, 4.8))
    bars = plt.bar(names, percentages, color=bar_colors)
    plt.ylim(0, 112)
    for bar, value in zip(bars, percentages):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            value + 2,
            f"{value:.1f}%",
            ha="center",
            va="bottom",
            fontsize=9,
        )
    title_text = "Top 10 Student Percentages" if len(df) > 10 else "Student Percentages"
    plt.title(title_text, fontsize=13, fontweight="bold")
    plt.ylabel("Percentage (%)")
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()

    bar_path = output_folder / "student_percentages.png"
    plt.savefig(bar_path, dpi=150)
    plt.close()
    chart_paths.append(bar_path)

    # --- Chart 2: Pass vs Fail (Pie Chart) ---
    labels = []
    values = []
    pie_colors = []

    if result_summary["passed"] > 0:
        labels.append("Pass")
        values.append(result_summary["passed"])
        pie_colors.append("#2E8B57")

    if result_summary["failed"] > 0:
        labels.append("Fail")
        values.append(result_summary["failed"])
        pie_colors.append("#D9534F")

    plt.figure(figsize=(6, 4.2))
    plt.pie(
        values,
        labels=labels,
        colors=pie_colors,
        autopct="%1.1f%%",
        startangle=90,
        textprops={"fontsize": 11},
    )
    plt.title("Pass vs Fail Distribution", fontsize=13, fontweight="bold")
    plt.tight_layout()

    pie_path = output_folder / "pass_fail_pie.png"
    plt.savefig(pie_path, dpi=150)
    plt.close()
    chart_paths.append(pie_path)

    # --- Chart 3: Subject-Wise Class Average (Bar Chart) ---
    averages = [round(float(df[subject].mean()), 2) for subject in subjects]

    plt.figure(figsize=(7, 4.4))
    bars = plt.bar(subjects, averages, color="#1F4E79")
    plt.ylim(0, 112)
    for bar, value in zip(bars, averages):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            value + 2,
            f"{value:.1f}",
            ha="center",
            va="bottom",
            fontsize=10,
        )
    plt.title("Subject-Wise Class Average", fontsize=13, fontweight="bold")
    plt.ylabel("Average Marks (out of 100)")
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()

    subject_path = output_folder / "subject_averages.png"
    plt.savefig(subject_path, dpi=150)
    plt.close()
    chart_paths.append(subject_path)

    return chart_paths