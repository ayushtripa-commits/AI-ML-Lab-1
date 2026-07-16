import requests
import pandas as pd

def extract_api(url):
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data)

if __name__ == "__main__":
    url = "https://jsonplaceholder.typicode.com/users"
    df = extract_api(url)
    print(df.head())