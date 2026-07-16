import pandas as pd

def transform_product(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df


if __name__ == "__main__":
    df = pd.read_json("data/raw/products.json")
    transformed_df = transform_product(df)
    print(transformed_df)