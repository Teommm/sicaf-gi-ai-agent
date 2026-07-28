from sqlalchemy import text

from app.core.database.engine import engine

try:

    with engine.connect() as conn:

        result = conn.execute(text("SELECT version();"))

        print(result.fetchone())

        print("\n✅ Conexión exitosa.")

except Exception as e:

    print(e)