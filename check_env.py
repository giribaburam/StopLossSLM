import os
import requests
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def check_setup():
    print(" --- PRE-FLIGHT CHECK ---")
    
    # 1. Check .env load
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or "your_sk" in api_key:
        print("ERROR: OpenAI API Key not found in .env")
    else:
        print(".env file loaded successfully.")

    # 2. Check Ollama Connection
    ollama_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    try:
        # Ping the Ollama tags endpoint to see if it's alive
        resp = requests.get(ollama_url.replace("/v1", "/api/tags"), timeout=2)
        if resp.status_code == 200:
            print(f"Ollama is running at {ollama_url}")
        else:
            print(f"Ollama responded with status {resp.status_code}")
    except:
        print(f"ERROR: Ollama not found. Is the app running at {ollama_url}?")

    # 3. Check Python Dependencies
    try:
        import pdfplumber
        import openpyxl
        print("PDF and Excel libraries are installed.")
    except ImportError as e:
        print(f"ERROR: Missing library: {e}")

if __name__ == "__main__":
    check_setup()