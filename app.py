import argparse
import json
import os
from src.validation import validate_data

def main():
    """
    Main function to parse command-line arguments and run the data validation application.
    """
    parser = argparse.ArgumentParser(description="Data Validation Application")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available commands")

    # --- Validate Command ---
    validate_parser = subparsers.add_parser("validate", help="Validate a single Excel file.")
    validate_parser.add_argument("--file", required=True, help="The path to the Excel file to validate.")
    validate_parser.add_argument("--output", default="validated_output.xlsx", help="The path to save the validation report.")

    # For now, we'll use a fixed schema. In the future, this could be loaded from a file or a command-line argument.
    schema = {
        'employee_id': 'int64',
        'name': 'object',
        'department': 'object',
        'hire_date': 'datetime64[ns]',
        'salary': 'int64'
    }

    args = parser.parse_args()

    if args.command == "validate":
        print(f"Starting validation for '{args.file}'...")
        if not os.path.exists(args.file):
            print(f"[ERROR] Input file not found: {args.file}")
            return

        validate_data(args.file, args.output, schema)
        print(f"Validation complete. Report saved to '{args.output}'.")

if __name__ == "__main__":
    main()
