
from sqlalchemy import inspect

from app.db.database import engine
from app.models import Base


inspector = inspect(engine)

database_tables = set(inspector.get_table_names())
model_tables = set(Base.metadata.tables.keys())

print("DATABASE TABLES:")
print(database_tables)

print("\nMODEL TABLES:")
print(model_tables)

print("\nMISSING IN DATABASE:")
print(model_tables - database_tables)

print("\nMISSING IN MODELS:")
print(database_tables - model_tables)

print("\nCOLUMN COMPARISON:")

for table_name in sorted(model_tables & database_tables):
    db_columns = {
        column["name"]
        for column in inspector.get_columns(table_name)
    }

    model_columns = set(
        Base.metadata.tables[table_name].columns.keys()
    )

    print(f"\n{table_name}")
    print("Missing in database:", model_columns - db_columns)
    print("Missing in models:", db_columns - model_columns)

engine.dispose()
