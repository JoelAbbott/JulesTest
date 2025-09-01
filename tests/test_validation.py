import pytest
import pandas as pd
import numpy as np
import openpyxl
from openpyxl.styles import PatternFill
import os

# This import will fail initially, which is expected in TDD.
from src.validation import validate_data

# Color codes used for cell styling
GREEN_FILL = "92D050"  # Light Green
YELLOW_FILL = "FFFF00" # Yellow
RED_FILL = "FF0000"    # Red

@pytest.fixture
def test_environment():
    """
    Fixture to set up test data and teardown output files.
    """
    input_file = "test_data.xlsx"
    output_file = "validated_output.xlsx"
    schema = {
        'employee_id': 'int64',
        'name': 'object',
        'department': 'object',
        'hire_date': 'datetime64[ns]',
        'salary': 'int64'
    }

    # Ensure the output file doesn't exist before the test
    if os.path.exists(output_file):
        os.remove(output_file)

    yield input_file, output_file, schema

    # Teardown: remove the output file after the test
    if os.path.exists(output_file):
        os.remove(output_file)

def test_validate_data_end_to_end(test_environment):
    """
    End-to-end test for the validate_data function.

    This test checks for:
    1. Correct identification and color-coding of valid, invalid (error), and missing (warning) data.
    2. Creation of the output Excel file.
    3. Presence and correctness of the Data_Lineage tab.
    """
    input_file, output_file, schema = test_environment

    # Run the validation function
    validate_data(input_file, output_file, schema)

    # 1. Check if the output file was created
    assert os.path.exists(output_file), "Output file was not created."

    # 2. Load the output file and check cell colors
    workbook = openpyxl.load_workbook(output_file)
    sheet = workbook['Validated_Data']

    # Expected colors for specific cells (row, col)
    # Note: openpyxl is 1-based, and we have a header row
    expected_colors = {
        (4, 3): YELLOW_FILL, # Missing department (Warning)
        (8, 4): YELLOW_FILL, # Missing hire_date (Warning)
        (5, 5): RED_FILL,    # 'Error' in salary (Error)
        (2, 1): GREEN_FILL,  # Valid employee_id (Pass)
        (2, 2): GREEN_FILL,  # Valid name (Pass)
    }

    for cell_coord, expected_color in expected_colors.items():
        row, col = cell_coord
        # Adjust for header: openpyxl rows are 1-based, our data starts at row 2
        cell = sheet.cell(row=row, column=col)
        cell_fill = cell.fill.fgColor.rgb
        # Openpyxl may return '00' + color, so we check for 'endwith'
        assert str(cell_fill).upper().endswith(expected_color), f"Cell {cell.coordinate} has wrong color. Expected {expected_color}, got {cell_fill}"

    # 3. Check for Data_Lineage tab
    assert "Data_Lineage" in workbook.sheetnames, "Data_Lineage tab not found."

    # 4. Check Data_Lineage content
    lineage_df = pd.read_excel(output_file, sheet_name="Data_Lineage")
    assert not lineage_df.empty
    assert "source_file" in lineage_df.columns
    assert lineage_df["source_file"].iloc[0] == input_file
