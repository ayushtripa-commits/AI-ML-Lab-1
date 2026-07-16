import pandas as pd

def transform_customer(df):
    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Convert column names to lowercase
    df.columns = [col.lower() for col in df.columns]

    return df


if __name__ == "__main__":
    df = pd.read_csv("data/raw/customers.csv")
    transformed_df = transform_customer(df)
    print(transformed_df)