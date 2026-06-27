from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_FILE = DATABASE_DIR / "cohortiq.duckdb"

EXCEL_FILES = {

    "admissions": DATA_DIR / "Admission.xlsx",

    "academics": DATA_DIR / "Academics.xlsx",

    "placements": DATA_DIR / "Placement.xlsx",

    "BranchIntake": DATA_DIR / "BranchIntake.xlsx",

    "Companies": DATA_DIR / "Companies.xlsx"
}