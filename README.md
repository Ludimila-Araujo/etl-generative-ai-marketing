ETL Generative AI Marketing

Projeto educacional de ETL (Extract, Transform, Load) desenvolvido com Python, voltado para estudos em Ciência de Dados e Engenharia de Dados, simulando um pipeline de marketing com possibilidade futura de uso de IA generativa.

🎯 Objetivo do Projeto

Demonstrar, de forma simples, reproduzível e didática, como funciona um pipeline ETL:

Extract: leitura de dados de usuários a partir de CSV

Transform: enriquecimento dos dados com mensagens de marketing

Load:

salvamento em CSV

simulação de envio para banco de dados (SQLite)

O projeto foi desenhado para ser compreendido por iniciantes

🗂 Estrutura do Projeto
etl-generative-ai-marketing/
│
├── data/
│   └── users.csv
│
├── output/
│   └── users_enriched.csv
│
├── pipeline.py
├── requirements.txt
└── README.md

⚙️ Tecnologias Utilizadas

Python 3.14.2

pandas

sqlite3 (biblioteca padrão)

🚀 Como Executar o Projeto

1️⃣ Criar ambiente virtual
python -m venv .venv
.venv\Scripts\activate

2️⃣ Instalar dependências
pip install -r requirements.txt

3️⃣ Executar o pipeline
python pipeline.py

🧠 Observação sobre IA Generativa

O pipeline foi arquitetado para suportar IA generativa no passo de Transform.
Por decisão de custo e governança, o projeto utiliza atualmente uma mensagem determinística, mantendo a versão com IA comentada no código como referência arquitetural.

📌 Próximos Passos Possíveis

Integração real com API de IA generativa
Validação de dados
Logs e monitoramento
Deploy em pipeline automatizado

👩🏽‍💻 Autoria

Projeto desenvolvido por Ludimila Araújo, como parte de estudos em Ciência de Dados e Engenharia de Dados.


## Status
Projeto em desenvolvimento - BootCamp Ciência de Dados Satander 2025
