import pandas as pd

def extract_json(file_path):
    df = pd.read_json(file_path)
    return df

if __name__ == "__main__":
    data = extract_json("data/raw/products.json")
    print(data)