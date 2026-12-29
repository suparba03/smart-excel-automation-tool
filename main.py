from pathlib import Path
import os
import tkinter as tk
from tkinter import filedialog, messagebox

from modules.read_excel import read_excel_file
from modules.data_cleaning import clean_student_data
from modules.calculations import process_student_results
from modules.charts import create_charts
from modules.report_generator import generate_excel_report

OUTPUT_DIR = Path("output_files")
OUTPUT_PATH = OUTPUT_DIR / "student_report.xlsx"


def select_excel_file():
    """Open a file picker dialog and auto-fill the subject columns."""
    file_path = filedialog.askopenfilename(
        title="Select Student Excel File",
        filetypes=[("Excel Files", "*.xlsx *.xlsm")],
    )
    if not file_path:
        return

    file_path_var.set(file_path)

    try:
        preview_df = read_excel_file(file_path)
        detected_subjects = [
            str(col).strip()
            for col in preview_df.columns
            if str(col).strip().lower() != "name"
        ]
        subjects_var.set(", ".join(detected_subjects))
        status_label.config(text="File loaded. Confirm subjects and click Generate Report.")
    except Exception as error:
        messagebox.showerror("Error Reading File", f"Could not read the Excel file:\n\n{error}")


def run_automation():
    """Run the full Excel automation pipeline and display the summary."""
    input_path = file_path_var.get().strip()
    subjects_text = subjects_var.get().strip()

    if not input_path:
        messagebox.showwarning("No File Selected", "Please select an Excel file first.")
        return

    subjects = [item.strip() for item in subjects_text.split(",") if item.strip()]
    if not subjects:
        messagebox.showwarning(
            "No Subjects Entered",
            "Please enter at least one subject column name (separated by commas).",
        )
        return

    try:
        # 1. Read the selected Excel file
        raw_df = read_excel_file(input_path)
        raw_df.columns = [str(col).strip() for col in raw_df.columns]

        if "Name" not in raw_df.columns:
            messagebox.showerror(
                "Missing Column",
                "The selected sheet needs a column named 'Name'.",
            )
            return

        missing_subjects = [sub for sub in subjects if sub not in raw_df.columns]
        if missing_subjects:
            messagebox.showerror(
                "Column Not Found",
                "These subject columns were not found in the Excel file:\n"
                f"{', '.join(missing_subjects)}",
            )
            return

        # 2. Clean the data
        clean_df, cleaning_summary = clean_student_data(raw_df, subjects)
        if clean_df.empty:
            messagebox.showerror("Empty Data", "No student records remained after cleaning.")
            return

        # 3. Calculate totals, percentages, grades, and pass/fail
        final_df, result_summary = process_student_results(clean_df, subjects)

        # 4. Generate charts
        chart_paths = create_charts(final_df, subjects, result_summary, output_dir="assets")

        # 5. Generate formatted Excel report
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        generate_excel_report(
            final_df,
            subjects,
            result_summary,
            cleaning_summary,
            str(OUTPUT_PATH),
            chart_paths=chart_paths,
        )

        # 6. Show summary inside the app window
        summary_lines = [
            "Report generated successfully!",
            "",
            "--- Cleaning Summary ---",
            f"Duplicate rows removed: {cleaning_summary['duplicates_removed']}",
            f"Blank cells found: {cleaning_summary['blank_count']}",
            f"Invalid marks fixed: {cleaning_summary['invalid_count']}",
            "",
            "--- Performance Summary ---",
            f"Total clean students: {result_summary['total_students']}",
            f"Topper: {result_summary['topper_name']} ({result_summary['topper_percentage']}%)",
            f"Passed: {result_summary['passed']}",
            f"Failed: {result_summary['failed']}",
            "",
            f"Saved to: {OUTPUT_PATH}",
        ]
        summary_box.config(state="normal")
        summary_box.delete("1.0", tk.END)
        summary_box.insert(tk.END, "\n".join(summary_lines))
        summary_box.config(state="disabled")

        status_label.config(text="Done! Click 'Open Report' to view in Excel.")
        open_button.config(state="normal")
        messagebox.showinfo("Success", f"Report saved to:\n{OUTPUT_PATH}")

    except PermissionError:
        messagebox.showerror(
            "File Is Open",
            "Could not save the report because student_report.xlsx is open in Excel.\n\n"
            "Please close Excel and click 'Generate Report' again.",
        )
    except Exception as error:
        messagebox.showerror("Error", f"Something went wrong:\n\n{error}")


def open_report():
    """Open the generated Excel report in Excel."""
    if not OUTPUT_PATH.exists():
        messagebox.showwarning("Report Not Found", "Generate a report first.")
        return
    os.startfile(OUTPUT_PATH)


# --- Build the Desktop Window ---
root = tk.Tk()
root.title("Smart Excel Automation Tool")
root.geometry("620x550")
root.minsize(580, 520)
root.configure(bg="#F4F6F9")

file_path_var = tk.StringVar()
subjects_var = tk.StringVar()

# Title banner
title_frame = tk.Frame(root, bg="#1F4E79", pady=14)
title_frame.pack(fill="x")

tk.Label(
    title_frame,
    text="Smart Excel Automation Tool",
    font=("Calibri", 18, "bold"),
    bg="#1F4E79",
    fg="white",
).pack()

tk.Label(
    title_frame,
    text="Clean data, calculate grades, create charts, and export a formatted report",
    font=("Calibri", 10),
    bg="#1F4E79",
    fg="#D9E1F2",
).pack()

# Main form area
content = tk.Frame(root, bg="#F4F6F9", padx=24, pady=16)
content.pack(fill="both", expand=True)

# File selection row
tk.Label(
    content,
    text="1. Select Excel File (.xlsx):",
    font=("Calibri", 11, "bold"),
    bg="#F4F6F9",
    anchor="w",
).pack(fill="x")

file_row = tk.Frame(content, bg="#F4F6F9")
file_row.pack(fill="x", pady=(4, 12))

file_entry = tk.Entry(
    file_row,
    textvariable=file_path_var,
    font=("Calibri", 10),
    state="readonly",
)
file_entry.pack(side="left", fill="x", expand=True, ipady=4)

tk.Button(
    file_row,
    text="Browse...",
    command=select_excel_file,
    font=("Calibri", 10, "bold"),
    bg="#E1E7F0",
    padx=12,
    pady=3,
).pack(side="left", padx=(8, 0))

# Subject columns row
tk.Label(
    content,
    text="2. Subject Columns (comma-separated, auto-filled):",
    font=("Calibri", 11, "bold"),
    bg="#F4F6F9",
    anchor="w",
).pack(fill="x")

tk.Entry(
    content,
    textvariable=subjects_var,
    font=("Calibri", 10),
).pack(fill="x", pady=(4, 14), ipady=4)

# Action buttons row
button_row = tk.Frame(content, bg="#F4F6F9")
button_row.pack(fill="x", pady=(0, 12))

tk.Button(
    button_row,
    text="Generate Report",
    command=run_automation,
    font=("Calibri", 11, "bold"),
    bg="#1F4E79",
    fg="white",
    padx=20,
    pady=6,
).pack(side="left")

open_button = tk.Button(
    button_row,
    text="Open Report",
    command=open_report,
    font=("Calibri", 11, "bold"),
    bg="#2E8B57",
    fg="white",
    padx=20,
    pady=6,
    state="disabled",
)
open_button.pack(side="left", padx=(10, 0))

# Summary output area
tk.Label(
    content,
    text="Summary:",
    font=("Calibri", 11, "bold"),
    bg="#F4F6F9",
    anchor="w",
).pack(fill="x")

summary_box = tk.Text(
    content,
    height=11,
    font=("Consolas", 9),
    state="disabled",
    bg="white",
    relief="solid",
    bd=1,
)
summary_box.pack(fill="both", expand=True, pady=(4, 8))

# Status bar text
status_label = tk.Label(
    content,
    text="Ready. Click 'Browse...' to pick an Excel file.",
    font=("Calibri", 9),
    bg="#F4F6F9",
    fg="#4A5568",
    anchor="w",
)
status_label.pack(fill="x")

root.mainloop()