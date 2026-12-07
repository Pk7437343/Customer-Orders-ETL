import os
import pandas as pd

from dotenv import load_dotenv

from sqlalchemy import URL, create_engine, text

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
    bind=engine
)


class Base(DeclarativeBase):
    pass


def load_data(df, table_name):

    create_table = """
    CREATE TABLE IF NOT EXISTS customer_orders (
        Order_ID VARCHAR(15) PRIMARY KEY,
        Customer_ID VARCHAR(15) NOT NULL,
        Customer_Name VARCHAR(30) NOT NULL,
        Email VARCHAR(100) NOT NULL,
        Order_Date DATE NOT NULL,
        Product_Category VARCHAR(30) NOT NULL,
        Quantity INT,
        Unit_Price DECIMAL(10,2),
        State VARCHAR(30),
        Order_Amount DECIMAL(12,2),
        Customer_Segment VARCHAR(20)
    )
    """

    with engine.connect() as conn:
        conn.execute(text(create_table))
        conn.commit()

    try:
        existing_df = pd.read_sql(
            f"SELECT Order_ID FROM {table_name}",
            con=engine
        )

        df = df[~df["Order_ID"].isin(existing_df["Order_ID"])]

    except Exception:
        pass

    if df.empty:
        print("No new records found to load.")
        return

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"{len(df)} new records loaded successfully.")# import os











# from dotenv import load_dotenv

# from sqlalchemy import URL, create_engine, text

# from sqlalchemy.orm import sessionmaker, DeclarativeBase


# load_dotenv()


# database_url = URL.create(
#     drivername="mysql+pymysql",
#     username=os.getenv("USER"),
#     password=os.getenv("PASSWORD"),
#     host=os.getenv("HOST"),
#     port=os.getenv("PORT"),
#     database=os.getenv("DB")
# )


# engine = create_engine(database_url)


# SessionLocal = sessionmaker(
#     bind=engine
# )


# class Base(DeclarativeBase):
#     pass


# def load_data(df, table_name):

#     create_table = """
#     CREATE TABLE IF NOT EXISTS customer_orders (
#         Order_ID VARCHAR(15) PRIMARY KEY,
#         Customer_ID VARCHAR(15) NOT NULL,
#         Customer_Name VARCHAR(30) NOT NULL,
#         Email VARCHAR(100) NOT NULL,
#         Order_Date DATE NOT NULL,
#         Product_Category VARCHAR(30) NOT NULL,
#         Quantity INT,
#         Unit_Price DECIMAL(10,2),
#         State VARCHAR(30),
#         Order_Amount DECIMAL(12,2),
#         Customer_Segment VARCHAR(20)
#     )
#     """

#     with engine.connect() as conn:
#         conn.execute(text(create_table))
#         conn.commit()

#     df.to_sql(
#         name=table_name,
#         con=engine,
#         if_exists="append",
#         index=False
#     )