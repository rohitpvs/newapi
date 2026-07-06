from sqlmodel import create_engine, Session

DATABASE_URL = "postgresql+psycopg2://postgres:0346@localhost:5432/dataset"

engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session