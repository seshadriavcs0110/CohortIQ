from pathlib import Path
from pipeline import run_pipeline
from analytics import build_slc
from analytics import build_views
from config import DATABASE_FILE


def initialize():

    if not Path(DATABASE_FILE).exists():

        print("Creating database...")

        run_pipeline()
    
        build_slc()
        
        build_views()

        print("Database Ready")