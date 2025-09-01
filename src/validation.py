import pandas as pd
import numpy as np
from openpyxl.styles import PatternFill

def validate_data(input_file: str, output_file: str, schema: dict):
    """
    Validates a spreadsheet against a given schema and generates a colored report.

    This function reads an Excel file, checks for missing values (warnings) and
    data type mismatches (errors), and then generates a new Excel file with
    cells colored to indicate their validation status:
    - Green: Pass (data is valid)
    - Yellow: Warning (data is missing)
    - Red: Error (data type is incorrect)

    Args:
        input_file (str): The path to the input Excel file.
        output_file (str): The path where the validated Excel report will be saved.
        schema (dict): A dictionary defining the expected data type for each column.
                       Example: {'column_name': 'int64', ...}
    """
    try:
        df = pd.read_excel(input_file)
    except FileNotFoundError:
        print(f"[FILE NOT FOUND] Cannot read '{input_file}'. Suggestion: Check the file path and ensure the file exists.")
        return
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return

    # --- Styling Logic ---
    GREEN_FILL = "92D050"
    YELLOW_FILL = "FFFF00"
    RED_FILL = "FF0000"

    def apply_styling(cell_value, column_name):
        """Applies color based on validation rules."""
        expected_dtype = schema.get(column_name)

        # 1. Check for missing values (Warning)
        if pd.isnull(cell_value):
            return f'background-color: #{YELLOW_FILL}'

        # 2. Check for data type mismatches (Error)
        # Try to convert to numeric if expected type is numeric
        if 'int' in str(expected_dtype) or 'float' in str(expected_dtype):
            if not isinstance(cell_value, (int, float, np.number)):
                # If it's a string, try to convert it
                if isinstance(cell_value, str):
                    if cell_value.isnumeric():
                        # It's a string but represents a number, so it's a pass
                        return f'background-color: #{GREEN_FILL}'
                return f'background-color: #{RED_FILL}'

        # Check for other types if necessary (e.g., datetime)
        elif 'datetime' in str(expected_dtype):
            if not isinstance(cell_value, pd.Timestamp):
                 return f'background-color: #{RED_FILL}'

        # 3. If all checks pass, it's valid (Pass)
        return f'background-color: #{GREEN_FILL}'

    # Apply styling to the dataframe
    styled_df = df.style.apply(lambda col: [apply_styling(cell, col.name) for cell in col], axis=0)

    # --- Data Lineage ---
    lineage_data = {
        "source_file": [input_file],
        "validation_timestamp": [pd.Timestamp.now()],
        "schema_used": [str(schema)]
    }
    lineage_df = pd.DataFrame(lineage_data)

    # --- Save Output ---
    try:
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            styled_df.to_excel(writer, index=False, sheet_name='Validated_Data')
            lineage_df.to_excel(writer, index=False, sheet_name='Data_Lineage')
    except Exception as e:
        print(f"An error occurred while writing the output file: {e}")
