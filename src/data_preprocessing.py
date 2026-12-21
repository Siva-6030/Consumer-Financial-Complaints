import pandas as pd

def load_data(path):
    return pd.read_csv(path, dtype={"ZIP code": str})

def clean_data(data):
    df = data.drop_duplicates().copy()
    df.columns = (df.columns.str.strip().str.lower().str.replace(" ", "_")
                  .str.replace("-", "_").str.replace("?", "", regex=False))
    for column in ["date_received", "date_sent_to_company"]:
        df[column] = pd.to_datetime(df[column], errors="coerce", utc=True)
    for column in df.select_dtypes(include=["object", "string"]).columns:
        df[column] = df[column].str.strip()
    defaults = {"company_public_response": "Not Provided", "tags": "No Tag",
                "state": "Unknown", "sub_issue": "Not Specified", "zip_code": "Unknown"}
    return df.fillna(defaults)
