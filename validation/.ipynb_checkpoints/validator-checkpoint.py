import logging
import pandas as pd

from mapping.mandatory_columns import MANDATORY_COLUMNS

# Configure Logging
logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class DataValidator:
    """
    Performs data quality validation on each dataset and
    generates a consolidated validation report.
    """

    def __init__(self):
        self.report = []

    def check_mandatory_columns(self, table_name, df):
        """
        Check whether all mandatory columns are present.
        """

        missing = []

        expected = MANDATORY_COLUMNS.get(table_name, [])

        for column in expected:
            if column not in df.columns:
                missing.append(column)

        return missing

    def validate(self, table_name, df):
        """
        Validate a dataframe and store the results.
        """

        row_count = len(df)
        column_count = len(df.columns)

        duplicate_rows = df.duplicated().sum()

        missing_values = df.isnull().sum().sum()

        empty_rows = df.isnull().all(axis=1).sum()

        missing_columns = self.check_mandatory_columns(
            table_name,
            df
        )

        # Detect Student ID column automatically
        student_cols = [
            "student_id",
            "register_number",
            "registration_number",
            "reg_no",
            "roll_no"
        ]

        student_col = None

        for col in student_cols:
            if col in df.columns:
                student_col = col
                break

        if student_col:
            missing_student_id = df[student_col].isnull().sum()
            duplicate_student_id = df[student_col].duplicated().sum()
        else:
            missing_student_id = "Column Not Found"
            duplicate_student_id = "Column Not Found"

        # Validation Status
        status = "PASS"

        if (
            duplicate_rows > 0 or
            missing_values > 0 or
            len(missing_columns) > 0
        ):
            status = "WARNING"

        # Save Report
        self.report.append({

            "Table": table_name,

            "Rows": row_count,

            "Columns": column_count,

            "Duplicate Rows": duplicate_rows,

            "Missing Values": missing_values,

            "Empty Rows": empty_rows,

            "Missing Student IDs": missing_student_id,

            "Duplicate Student IDs": duplicate_student_id,

            "Missing Columns": ", ".join(missing_columns),

            "Status": status

        })

        # Log Validation Summary
        logging.info(
            f"{table_name} validated successfully | "
            f"Rows={row_count}, "
            f"Duplicates={duplicate_rows}, "
            f"MissingValues={missing_values}, "
            f"Status={status}"
        )

    def generate_report(self):
        """
        Return validation report as a DataFrame.
        """
        return pd.DataFrame(self.report)