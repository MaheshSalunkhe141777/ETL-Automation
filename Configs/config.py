DRIVER = "{ODBC Driver 18 for SQL Server}"
SERVER_NAME = "127.0.0.1,1433"
DATABASE_NAME = "AdventureWorksDW_3"


CONNECTION_STRING = (
    f"Driver={DRIVER};"
    f"Server={SERVER_NAME};"
    f"Database={DATABASE_NAME};"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)
