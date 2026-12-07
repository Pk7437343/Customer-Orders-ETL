def derive_segment(order_amount):

    if order_amount >= 50000:
        return "Premium"

    elif order_amount >= 20000:
        return "Gold"

    elif order_amount >= 5000:
        return "Silver"

    else:
        return "Standard"


def transform_data(df):
    df["Order_Amount"] = (df["Quantity"]*df["Unit_Price"])
    df["Customer_Segment"] = (df["Order_Amount"].apply(derive_segment))
    return df