# Smart Excel Automation Tool

A Python desktop application built with Tkinter, Pandas, NumPy, OpenPyXL, and Matplotlib that cleans messy student mark sheets, calculates results, creates charts, and exports formatted multi-sheet Excel reports.

## Features
- **Desktop GUI (Tkinter):** Pick any `.xlsx` / `.xlsm` file, auto-detect subject columns, generate reports, and open them directly in Excel *(Windows `os.startfile`)*.
- **Data Cleaning:** Trims and capitalizes student names, removes duplicate rows, coerces non-numeric values, flags blank cells, and replaces invalid marks (`< 0` or `> 100`) with `0`.
- **Automatic Calculations:** Computes totals, percentages, letter grades (`A+` to `F`), Pass/Fail status, rankings, topper, and subject-wise averages.
- **Formatted Excel Output:** Creates `Student Report` and `Summary` tabs with styled headers, borders, alternating row shading, frozen panes, column filters, and green/red Pass/Fail badges.
- **Visual Analytics:** Generates and embeds bar and pie charts (student percentages, pass/fail split, and subject averages) using Matplotlib.

## Folder Structure
```text
Excel_Automation/
├── main.py                    # Tkinter desktop app entry point
├── create_excel.py            # Small sample file generator
├── create_500_students.py     # 500-student messy dataset generator
├── requirements.txt
├── .gitignore
├── input_files/
├── output_files/
├── assets/
└── modules/
    ├── read_excel.py
    ├── data_cleaning.py
    ├── calculations.py
    ├── charts.py
    └── report_generator.py
```

## How to Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python create_500_students.py
python main.py
```