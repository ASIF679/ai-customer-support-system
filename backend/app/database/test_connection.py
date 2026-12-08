from sqlalchemy import text
from backend.app.database.session import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("PostgreSQL connection successful:", result.scalar())

except Exception as error:
    print("PostgreSQL connection failed:", error)

finally:
    engine.dispose()