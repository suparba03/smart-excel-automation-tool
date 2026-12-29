import pandas as pd


def read_excel_file(file_path):
    """Read an Excel file and return it as a Pandas DataFrame."""
    df = pd.read_excel(file_path)
    return df