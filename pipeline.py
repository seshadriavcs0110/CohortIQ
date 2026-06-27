from etl.ingest import ExcelIngestion      # or etl.ingest if you renamed the file
from etl.transform import DataTransformer
from etl.load import DuckDBLoader
from validation.validator import DataValidator


def run_pipeline():

    # Step 1: Read Excel files
    ingestion = ExcelIngestion()
    data = ingestion.load_excel()
    print(data["admissions"].columns.tolist())
    
    # Step 2: Clean data
    cleaned = {}

    # Step 3: Validate data
    validator = DataValidator()

    for name, df in data.items():

        cleaned_df = DataTransformer.clean_dataframe(df)
        #print(cleaned_df.dtypes)
        cleaned[name] = cleaned_df
        validator.validate(name, cleaned_df)

    # Step 4: Load into DuckDB
    loader = DuckDBLoader()
    loader.load(cleaned)

    print("\nTables Created")
    loader.show_tables()

    # Step 5: Generate Validation Report
    report = validator.generate_report()

    print("\nValidation Report")
    print(report)

    report.to_excel(
        "database/Data_Validation_Report.xlsx",
        index=False
    )

    print("\nValidation report saved successfully.")

    loader.close()


if __name__ == "__main__":
    run_pipeline()