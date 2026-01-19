import pandas as pd


#Função para extrair dados a partir de um arquivo csv:

def extract_users(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    return df

#Parte do código dedicada a Trasnformação ou Modificação dos Dados

def transform_users(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # padronização do nome 
    if "name" in df.columns:
        df["name"] = df["name"].str.title()

    # cria uma nova coluna de segmento
    df["segmento"] = "marketing_lead"

    return df


#A função abaixo cria uma mensagem para cada correntista
def generate_news(name: str) -> str:
    return f"{name}, investir hoje é cuidar do seu futuro financeiro."

"""
Versão alternativa com IA (não ativa por custo):

def generate_news(name: str) -> str:
    prompt = f"Crie uma mensagem curta, divertida e amigável para {name} sobre a importância de investir."
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um especialista em marketing bancário."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
"""

#Código dedidaco a parte de Carregamento dos Dados (Loading):

def load_to_csv(df: pd.DataFrame, output_path: str):
    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    users = extract_users("data/users.csv")

    users["news"] = users["name"].apply(generate_news)

    print(users)

if __name__ == "__main__":
    users = extract_users("data/users.csv")
    users_transformed = transform_users(users)
    load_to_csv(users_transformed, "output/users_enriched.csv")
    print("Pipeline executado com sucesso!")






