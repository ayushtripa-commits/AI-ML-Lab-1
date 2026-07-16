import pandas as pd

def extract_csv(file_path):
    df = pd.read_csv(file_path)
    return df

if __name__ == "__main__":
    data = extract_csv("data/raw/customers.csv")
    print(data)