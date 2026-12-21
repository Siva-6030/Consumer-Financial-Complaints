from sklearn.model_selection import train_test_split

CATEGORICAL = ["product", "sub_product", "issue", "sub_issue", "company", "state", "tags", "submitted_via"]
NUMERICAL = ["year", "month", "weekday_num"]
RESPONSES = {"closed with monetary relief": 1, "closed with non-monetary relief": 1,
             "closed with explanation": 0, "closed without relief": 0, "closed": 0}
UNKNOWN = ["not provided", "no tag", "not specified", "not available", "n/a", "none", "nan", ""]

def build_features(df):
    target = df["company_response_to_consumer"].str.lower().map(RESPONSES)
    data = df[target.notna()].copy()
    data["year"] = data["date_received"].dt.year
    data["month"] = data["date_received"].dt.month
    data["weekday_num"] = data["date_received"].dt.dayofweek
    for column in CATEGORICAL:
        values = data[column].astype(str)
        data[column] = values.where(~values.str.lower().isin(UNKNOWN), "Unknown")
    return data[CATEGORICAL + NUMERICAL], target.dropna().astype(int)

def split_data(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)
    X_train, X_test = X_train.copy(), X_test.copy()
    for column in CATEGORICAL:
        top = X_train[column].value_counts().head(50).index
        for part in (X_train, X_test):
            part[column] = part[column].where(part[column].isin(top), "Other")
    return X_train, X_test, y_train, y_test
