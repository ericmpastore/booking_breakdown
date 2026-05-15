import duckdb
import os

def get_from_db(in_file,table_name):
    # Configure connection, EPastore 05/15/2026
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    CSV_FILE = os.path.join(SCRIPT_DIR,in_file)
    TABLE_NAME = table_name
    DB_PATH = os.path.join(SCRIPT_DIR,"my_database.duckdb")

    # Connect to Database, EPastore 05/15/2026
    con = duckdb.connect(DB_PATH)

    # Load data into database and close connection, EPastore 05/15/2026
    con.sql(
        f"""
            CREATE OR REPLACE TABLE {TABLE_NAME} AS
            SELECT *
            FROM read_csv('{CSV_FILE}')
        """
    )

    con.close()

