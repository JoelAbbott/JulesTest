import pandas as pd
import numpy as np

def create_test_data():
    """
    Generates a test Excel file with deliberate data quality issues.

    The generated file, 'test_data.xlsx', will contain a mix of correct data,
    missing values (NaN), and incorrect data types to be used for testing
    the data validation application.
    """
    data = {
        'employee_id': [1, 2, 3, 4, 5, 6, 7, 8],
        'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Henry'],
        'department': ['Sales', 'Marketing', np.nan, 'Sales', 'HR', 'Engineering', 'Marketing', 'Engineering'],
        'hire_date': ['2022-01-15', '2021-03-20', '2023-05-10', '2022-02-28', '2020-11-01', '2021-07-12', np.nan, '2023-09-01'],
        'salary': [70000, 80000, 95000, 'Error', 65000, 120000, 75000, '130000']
    }
    df = pd.DataFrame(data)

    # Convert hire_date to datetime objects, NaT for missing values
    df['hire_date'] = pd.to_datetime(df['hire_date'])

    # Save to Excel
    try:
        df.to_excel("test_data.xlsx", index=False, engine='openpyxl')
        print("Successfully created 'test_data.xlsx'")
    except Exception as e:
        print(f"Error creating 'test_data.xlsx': {e}")

if __name__ == "__main__":
    create_test_data()
