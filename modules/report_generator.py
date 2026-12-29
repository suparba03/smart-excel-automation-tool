from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as ExcelImage


def generate_excel_report(
    df, subjects, result_summary, cleaning_summary, output_path, chart_paths=None
):
    """Create a formatted multi-sheet Excel report with embedded charts."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Student Report"

    # Reusable styles
    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    zebra_fill = PatternFill(start_color="F2F6FC", end_color="F2F6FC", fill_type="solid")

    pass_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    pass_font = Font(name="Calibri", size=11, bold=True, color="006100")
    fail_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
    fail_font = Font(name="Calibri", size=11, bold=True, color="9C0006")

    center_align = Alignment(horizontal="center", vertical="center")
    left_align = Alignment(horizontal="left", vertical="center")

    thin_side = Side(style="thin", color="BFBFBF")
    border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    # --- Sheet 1: Student Report ---
    headers = list(df.columns)
    ws.append(headers)

    for row in df.values.tolist():
        ws.append(row)

    # Style header row (row 1)
    for col_idx in range(1, ws.max_column + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
        cell.border = border
    ws.row_dimensions[1].height = 24

    # Style data rows (row 2 onward)
    for row_idx in range(2, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            col_name = headers[col_idx - 1]
            cell.border = border

            if col_name == "Name":
                cell.alignment = left_align
            else:
                cell.alignment = center_align

            if row_idx % 2 == 0:
                cell.fill = zebra_fill

            if col_name == "Percentage":
                cell.number_format = "0.00"

            if col_name == "Result":
                if cell.value == "Pass":
                    cell.fill = pass_fill
                    cell.font = pass_font
                elif cell.value == "Fail":
                    cell.fill = fail_fill
                    cell.font = fail_font

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for col_idx in range(1, ws.max_column + 1):
        col_letter = get_column_letter(col_idx)
        max_length = 0
        for row_idx in range(1, ws.max_row + 1):
            value = ws.cell(row=row_idx, column=col_idx).value
            if value is not None:
                max_length = max(max_length, len(str(value)))
        ws.column_dimensions[col_letter].width = max(max_length + 7, 14)

    # --- Sheet 2: Summary ---
    summary_ws = wb.create_sheet(title="Summary")

    summary_ws.merge_cells("A1:B1")
    title_cell = summary_ws["A1"]
    title_cell.value = "Student Performance Summary"
    title_cell.font = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
    title_cell.fill = header_fill
    title_cell.alignment = center_align
    summary_ws.row_dimensions[1].height = 30

    for col_idx, heading in enumerate(["Metric", "Value"], start=1):
        cell = summary_ws.cell(row=3, column=col_idx, value=heading)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
        cell.border = border
    summary_ws.row_dimensions[3].height = 22

    summary_rows = [
        ("Total Clean Students", result_summary["total_students"]),
        ("Topper Name", result_summary["topper_name"]),
        ("Topper Percentage (%)", float(result_summary["topper_percentage"])),
        ("Passed Students", result_summary["passed"]),
        ("Failed Students", result_summary["failed"]),
        ("Duplicate Rows Removed", cleaning_summary["duplicates_removed"]),
        ("Blank Cells Found", cleaning_summary["blank_count"]),
        ("Invalid Marks Fixed", cleaning_summary["invalid_count"]),
    ]

    for subject in subjects:
        avg_score = round(float(df[subject].mean()), 2)
        summary_rows.append((f"{subject} Class Average", avg_score))

    for row_idx, (metric, value) in enumerate(summary_rows, start=4):
        label_cell = summary_ws.cell(row=row_idx, column=1, value=metric)
        val_cell = summary_ws.cell(row=row_idx, column=2, value=value)

        label_cell.alignment = left_align
        val_cell.alignment = center_align
        label_cell.border = border
        val_cell.border = border

        if row_idx % 2 == 0:
            label_cell.fill = zebra_fill
            val_cell.fill = zebra_fill

        if "Percentage" in metric or "Average" in metric:
            val_cell.number_format = "0.00"

    summary_ws.column_dimensions["A"].width = 28
    summary_ws.column_dimensions["B"].width = 18

    # Place charts vertically in column D with automatic scaling so circles stay round
    if chart_paths:
        summary_ws.column_dimensions["C"].width = 4
        start_row = 3
        for chart_path in chart_paths:
            img = ExcelImage(str(chart_path))
            scale = 480 / img.width
            img.width = 480
            img.height = int(img.height * scale)
            summary_ws.add_image(img, f"D{start_row}")
            start_row += int(img.height / 20) + 3

    wb.save(output_path)