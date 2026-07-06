from sqlmodel import create_engine

DATABASE_URL = "postgresql+psycopg2://postgres:0346@localhost:5432/dataset"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    print("Database Connected Successfully")

    


    