import os
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

base = Path(r"d:\DataForge_EDA_sprint_2026_Laiba\DataForge_EDA_Sprint_2026_Laiba")
in_path = base / "02_excel" / "dataset_raw.csv.csv"
out_path = base / "02_excel" / "p2_excel_cleaning.xlsx"

# Load and clean data
raw_df = pd.read_csv(in_path)
df = raw_df.drop_duplicates().copy()

# Parse dates correctly for dd/mm/yyyy input
for col in ["Order Date", "Ship Date"]:
    df[col] = pd.to_datetime(df[col], errors="coerce", dayfirst=True)

# Convert sales to numeric
if "Sales" in df.columns:
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

# Create workbook and worksheet
wb = Workbook()
ws = wb.active
ws.title = "Cleaned Data"

# Write headers and rows
ws.append(list(df.columns))
for row in df.itertuples(index=False, name=None):
    ws.append(list(row))

# Highlight missing values
fill = PatternFill(fill_type="solid", fgColor="FFF2CC")
font = Font(color="9C6500")
for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
    for cell in row:
        if cell.value is None or (isinstance(cell.value, float) and pd.isna(cell.value)) or (isinstance(cell.value, str) and cell.value.strip() == ""):
            cell.fill = fill
            cell.font = font

# Format date columns
for col_idx, col_name in enumerate(df.columns, start=1):
    if col_name in ["Order Date", "Ship Date"]:
        col_cells = list(ws.iter_cols(min_col=col_idx, max_col=col_idx, min_row=2, max_row=ws.max_row))[0]
        for cell in col_cells:
            if cell.value is not None and hasattr(cell.value, "strftime"):
                cell.number_format = "yyyy-mm-dd"

# Add Excel table
start_ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"
table = Table(displayName="Table1", ref=start_ref)
table.tableStyleInfo = TableStyleInfo(
    name="TableStyleMedium2",
    showFirstColumn=False,
    showLastColumn=False,
    showRowStripes=True,
    showColumnStripes=False,
)
ws.add_table(table)

# Auto-fit columns and freeze header
for col in ws.columns:
    max_length = max(len(str(cell.value)) if cell.value is not None else 0 for cell in col)
    ws.column_dimensions[get_column_letter(col[0].column)].width = min(max_length + 2, 50)
ws.freeze_panes = "A2"

wb.save(out_path)
print(f"Saved workbook to {out_path}")
print(f"Rows after cleaning: {len(df)}")
print("Missing values per column:")
print(df.isna().sum())
