import pandas as pd
import re


def valid_email(email):
    if pd.isna(email):
        return False
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return bool(re.match(pattern, str(email)))


def valid_date(date):
    try:
        pd.to_datetime(date)
        return True
    except:
        return False




def validate_data(df):

    duplicate_condition = df["Order_ID"].duplicated()

    email_condition = ~df["Email"].str.match(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$',na=False)
    date_condition = pd.to_datetime(df["Order_Date"],errors="coerce").isna()
    category_condition = (df["Product_Category"].isna())

    quantity_condition = (pd.to_numeric(df["Quantity"], errors="coerce") < 0)
    price_condition = (pd.to_numeric(df["Unit_Price"],errors="coerce").isna())
    state_condition = (df["State"].isna())
    name_condition = (df["Customer_Name"].str.len() > 30)
    reject_df = df[duplicate_condition]
    reject_df = pd.concat([
        reject_df,
        df[email_condition],
        df[date_condition],
        df[category_condition],
        df[quantity_condition],
        df[price_condition],
        df[state_condition],
        df[name_condition]
    ])

    reject_df = reject_df.drop_duplicates()

    return reject_df