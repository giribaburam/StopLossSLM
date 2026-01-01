from pathlib import Path

# Automatically finds the root of your project
ROOT_DIR = Path(__file__).parent.parent.absolute()

# Standardized folder mapping - Added 'input' and 'output' keys
PATHS = {
    "input": ROOT_DIR / "data" / "input",
    "output": ROOT_DIR / "data" / "output",
    "intake": ROOT_DIR / "data" / "input",  # Alias for backward compatibility
    "audit": ROOT_DIR / "data" / "input",   # Alias for backward compatibility
    "logs": ROOT_DIR / "logs"
}

# Ensure all folders exist
for path in PATHS.values():
    path.mkdir(parents=True, exist_ok=True)

# utils/config.py additions
AI_CONFIG = {
    "provider": "ollama", # Options: "ollama", "lm_studio", "openai"
    "model": "mistral"    # Options: "llama3.2", "mistral", "gpt-4o", "Qwen 2.5" 
}