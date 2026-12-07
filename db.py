import os
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()

database_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("USER"),
    password=os.getenv("PASSWORD"),
    host=os.getenv("HOST"),
    port=os.getenv("PORT"),
    database=os.getenv("DB")
)

engine = create_engine(database_url)

SessionLocal = sessionmaker(
    bind=engine,
    # autocommit=False,
    # autoflush=False
)

class Base(DeclarativeBase):
    pass


def load_data(df, table_name):
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )