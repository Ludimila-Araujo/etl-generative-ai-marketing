import pandas as pd

# Parte do código dedicada à Transformação dos Dados
def transform_users(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # padronização do nome 
    if "name" in df.columns:
        df["name"] = df["name"].str.title()

    # cria uma nova coluna de segmento
    df["segmento"] = "marketing_lead"

    return df


def generate_news(name: str) -> str:
    return f"{name}, investir hoje é cuidar do seu futuro financeiro."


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