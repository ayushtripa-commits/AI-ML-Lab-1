import pandas as pd

def transform_order(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df


if __name__ == "__main__":
    df = pd.read_csv("data/raw/orders.csv")
    transformed_df = transform_order(df)
    print(transformed_df)