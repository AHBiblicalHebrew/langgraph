from dotenv import load_dotenv
import os

load_dotenv()  # take environment variables from .env.


SUPABASE_URL=os.getenv("SUPABASE_URL", None)
GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY", None)
LANGSMITH_API_KEY=os.getenv("LANGSMITH_API_KEY", None)
REDIS_URI=os.getenv("REDIS_URI", None)
DATABASE_URI=os.getenv("DATABASE_URI", None)

MSSQL_USER=os.getenv("MSSQL_USER", None)
MSSQL_PASSWORD=os.getenv("MSSQL_PASSWORD", None)
MSSQL_HOST=os.getenv("MSSQL_HOST", None)
MSSQL_PORT=os.getenv("MSSQL_PORT", None)
MSSQL_DB=os.getenv("MSSQL_DB", None)
MSSQL_DRIVER=os.getenv("MSSQL_DRIVER", None)


required_env_vars = [
    "MSSQL_USER",
    "MSSQL_PASSWORD",
    "MSSQL_HOST",
    "MSSQL_PORT",
    "MSSQL_DB",
    "GOOGLE_API_KEY",
    "MSSQL_DRIVER",
]

for var in required_env_vars:
    if not var:
        raise ValueError(f"Missing required environment variable: {var}")