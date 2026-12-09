import pandas as pd
from validation import validate_data
from transformation import transform_data
from db import load_data

def extract():
    df = pd.read_csv("customer_orders_day2.csv")
    df.columns = df.columns.str.strip()
    df = df.replace("-", pd.NA)
    return df

def clean_data(df, reject_df):
    reject_orders = reject_df["Order_ID"].unique()
    clean_df = df[~df["Order_ID"].isin(reject_orders)].copy()

    clean_df = clean_df.drop_duplicates(subset="Order_ID")
    clean_df["Quantity"] = pd.to_numeric(clean_df["Quantity"],errors="coerce")
    clean_df["Unit_Price"] = pd.to_numeric(clean_df["Unit_Price"],errors="coerce")
    clean_df["Order_Date"] = pd.to_datetime(clean_df["Order_Date"])

    return clean_df


def reconciliation(raw_df, reject_df, final_df):

    print("reconciliation")
    print(f"Original Record Count : {len(raw_df)}")
    print(f"Rejected Record Count : {len(reject_df)}")
    print(f"Loaded Record Count : {len(final_df)}")

    print("\nRejection Summary")

    if "Reason" in reject_df.columns:
        print(reject_df["Reason"].value_counts())
    else:
        print("reason not found")
        print("column available:")
        print(reject_df.columns)



def main():

    print("reading csv file")
    raw_df = extract()

    print("validation in raw file")
    reject_df = validate_data(raw_df)

    print("rejected records")
    print(reject_df)

    reject_df.to_csv("rejects.csv", index=False)

    print("Cleaning Data")
    clean_df = clean_data(raw_df,reject_df)

    print("Transformations")
    final_df = transform_data(clean_df)

    final_df.to_csv("cleaned_customer_orders_day2.csv",index=False)

       
    print("Loading To MySQL")
    load_data(final_df,"customer_orders_day2")
    print(reject_df.columns)  
    reconciliation(raw_df,reject_df,final_df) 
    print("success")


if __name__ == "__main__":
    main()


