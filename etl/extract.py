import pandas as pd

#Função para extrair dados a partir de um arquivo csv:

def extract_users(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    return df