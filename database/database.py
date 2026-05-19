import os
from sqlmodel import create_engine, Session
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:5432/RRHH"

engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session


def create_db_and_tables():
    # Las tablas se crean automáticamente en PostgreSQL al iniciar [cite: 10]
    SQLModel.metadata.create_all(engine)