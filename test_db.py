from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

# Update these to match your db_config.py
DB_USER = 'root'
DB_PASS = 'Aptesh@2244'
DB_HOST = 'localhost'
DB_NAME = 'university_event_db'

uri = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

try:
    engine = create_engine(uri)
    connection = engine.connect()
    print("💡 Database Connected Successfully!")
    connection.close()
except OperationalError as e:
    print("❌ Failed to connect to the database.")
    print("Error message:", e)