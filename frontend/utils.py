import pandas as pd


def to_dataframe(data):

    if not data:
        return pd.DataFrame()
    
    if isinstance(data,dict):
        if "expenses" in data:
            return pd.DataFrame(data["expenses"])
    
        return pd.DataFrame([data])

    return pd.DataFrame(data)


def currency(value):

    return f"₹{value:,.2f}"