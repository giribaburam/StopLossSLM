import os
import ollama
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

load_dotenv()

class AIFactory:
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
        
        # Determine if we have a valid-looking key
        if self.openai_key and self.openai_key.startswith("sk-"):
            print("OpenAI Key found. Using GPT-4o for Reasoning.")
            self.mapping_client = OpenAIProvider(model_name="gpt-4o")
        else:
            print("OpenAI Key NOT found. Falling back to local Ollama for Reasoning.")
            # Fallback: Use the local model even for the 'Mapping' step
            self.mapping_client = OllamaProvider(model_name="llama3.2")
        
        # Formatting is always handled by local SLM to save costs
        self.formatting_client = OllamaProvider(model_name="llama3.2")

    def get_mapping_client(self):
        return self.mapping_client

    def get_formatting_client(self):
        return self.formatting_client

# Keep the provider classes below the factory or in the same file
class OllamaProvider:
    def __init__(self, model_name):
        self.model_name = model_name

    def ask(self, prompt, system_role="Assistant", is_json=False):
        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[{'role': 'system', 'content': system_role}, {'role': 'user', 'content': prompt}],
                format="json" if is_json else None
            )
            return response['message']['content']
        except Exception as e:
            return f"Local Ollama Error: {e}"

class OpenAIProvider:
    def __init__(self, model_name):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model_name = model_name

    def ask(self, prompt, system_role, is_json=False):
        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[{"role": "system", "content": system_role}, {"role": "user", "content": prompt}],
                response_format={"type": "json_object"} if is_json else None
            )
            return response.choices[0].message.content
        except OpenAIError as e:
            print(f"OpenAI API Error: {e}. Falling back to local model for this request...")
            # Runtime Fallback: If the API call fails (e.g., billing issue)
            fallback = OllamaProvider(model_name="llama3.2")
            return fallback.ask(prompt, system_role, is_json)

# Initialize global factory
ai_factory = AIFactory()
# Create a neutral 'ai' instance that modules can use directly
# This gives the modules the .ask() method they are looking for
ai = ai_factory.get_mapping_client()