from dotenv import load_dotenv
import os

def load_config(app):
    # carrega var de ambiente do arquivo .env
    load_dotenv()
    app.config["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")