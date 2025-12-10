import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

PASTA_DOCUMENTS = "./documentos"
PASTA_DB = "./banco_vetorial"
NOME_COLECAO = "conhecimento_empresa"
MODELO_IA = "openai/gpt-oss-20b"