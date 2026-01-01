import ollama
from openai import OpenAI  # pip install openai
import logging
import sys

# Standardized Interface
class BaseAIProvider:
    def ask(self, prompt, system_role, is_json=False):
        print(f"--- DEBUG: Sending request to model: {self.model_name} ---")
        raise NotImplementedError

# Provider 1: Ollama (Local SLM)
class OllamaProvider(BaseAIProvider):
    def ask(self, prompt, system_role="You are a helpful assistant", is_json=False):
        response = ollama.chat(
            model=self.model_name,
            messages=[{'role': 'system', 'content': system_role}, {'role': 'user', 'content': prompt}],
            format="json" if is_json else None
        )
        return response['message']['content']

# Provider 2: OpenAI Compatible (LM Studio, LocalAI, or actual OpenAI)
class OpenAICompatibleProvider(BaseAIProvider):
    def __init__(self, base_url, api_key, model_name):
        self.client = OpenAI(base_url=base_url, api_key=api_key)
        self.model_name = model_name

    def ask(self, prompt, system_role, is_json=False):
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role": "system", "content": system_role}, {"role": "user", "content": prompt}],
            response_format={"type": "json_object"} if is_json else None
        )
        return response.choices[0].message.content

# --- THE FACTORY ---
def get_ai_client(provider_type="ollama", model="llama3.2"):
    if provider_type == "ollama":
        client = OllamaProvider()
        client.model_name = model
        return client
    elif provider_type == "lm_studio":
        return OpenAICompatibleProvider(base_url="http://localhost:1234/v1", api_key="lm-studio", model_name=model)
    elif provider_type == "openai":
        return OpenAICompatibleProvider(base_url=None, api_key="YOUR_KEY", model_name=model)
    else:
        raise ValueError(f"Unknown provider: {provider_type}")

# Initialize based on global setting
ai = get_ai_client(provider_type="ollama", model="llama3.2")