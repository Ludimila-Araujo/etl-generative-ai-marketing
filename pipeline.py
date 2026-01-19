from etl.extract import extract_users
from etl.transform import transform_users, generate_news
from etl.load import load_to_csv

def run_pipeline():
    users = extract_users("data/users.csv")
    users = transform_users(users)
    users["news"] = users["name"].apply(generate_news)
    load_to_csv(users, "output/users_enriched.csv")

if __name__ == "__main__":
    run_pipeline()
    print("Pipeline executado com sucesso!")







