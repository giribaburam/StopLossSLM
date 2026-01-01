import pandas as pd
import pdfplumber
import json
from pathlib import Path
# Import the factory instance from your client
from utils.ai_client import ai_factory

import re # JSON Robustness

def clean_json_string(raw_content):
    """Removes markdown backticks and whitespace from AI responses."""
    # This regex finds text inside ```json {data} ``` or ``` {data} ```
    clean_text = re.sub(r"```(?:json)?\n?([\s\S]*?)\n?```", r"\1", raw_content)
    return clean_text.strip()

class CarrierIntake:
    def __init__(self):
        self.input_dir = Path("data/input")
        self.output_dir = Path("data/output")
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize our specialized clients from the factory
        self.mapper = ai_factory.get_mapping_client() # GPT-4o
        self.formatter = ai_factory.get_formatting_client() # Llama 3.2

    def extract_raw_content(self, file_path):
        """Extracts text from CSV, Excel, PDF, or Text."""
        ext = file_path.suffix.lower()
        # HEARTBEAT 1: Reading file
        print(f"  [DEBUG] Reading file: {file_path.name}...")

        try:
            if ext == ".csv":
                return pd.read_csv(file_path).to_string()
            elif ext in [".xlsx", ".xls"]:
                return pd.read_excel(file_path, engine='openpyxl').to_string()
            elif ext == ".pdf":
                with pdfplumber.open(file_path) as pdf:
                    return "\n".join([page.extract_text(layout=True) or "" for page in pdf.pages])
            else:
                return file_path.read_text(encoding="utf-8", errors="ignore")
        except Exception as e:
            print(f"Error reading {file_path.name}: {e}")
            return ""

    def run(self):
        print(" --- STARTING UNIVERSAL CARRIER INTAKE ---")
        
        for file in self.input_dir.iterdir():
            if file.is_dir() or file.name.startswith("."):
                continue

            # 1. Extraction
            raw_text = self.extract_raw_content(file)
            if not raw_text.strip():
                continue

            # 2. LLM Semantic Mapping (Intelligence Layer)
            print(f"Mapping fields for {file.name} using LLM...")
            # HEARTBEAT 2: Sending to GPT-4o
            print(f"  [DEBUG] Sending {file.name} to Mapper (Intelligence Layer)...")
            mapping_prompt = f"""
            Identify core claim rows. Ignore 'Total', 'Subtotal', or metadata headers.
            Map columns to: Claimant ID, Diagnosis, and Net Paid Amount.
            
            DATA:
            {raw_text[:4000]} # Truncate to stay within context limits if needed
            """
            mapped_reasoning = self.mapper.ask(
                prompt=mapping_prompt,
                system_role="You are an expert insurance data analyst. Normalize messy carrier reports."
            )

            # 3. SLM Standardization (Format Layer)
            print(f"Formatting JSON for {file.name} using Local SLM...")
            # HEARTBEAT 3: Sending to Llama 3.2
            print(f"  [DEBUG] Formatting {file.name} with Local SLM...")
            json_prompt = f"""
            Convert the following analysis into a strict JSON list.
            Use keys: "claimant_id", "diagnosis", "paid_amount".
            Ensure 'paid_amount' is a number, not a string with '$'.
            
            ANALYSIS:
            {mapped_reasoning}
            """
            standardized_json = self.formatter.ask(
                prompt=json_prompt,
                system_role="Return ONLY a JSON array. No conversational text.",
                is_json=True
            )

            final_save = clean_json_string(standardized_json)

            # 4. Save to Output
            out_file = self.output_dir / f"{file.stem}_standard.json"
            with open(out_file, "w") as f:
                f.write(final_save)
            
            print(f"Success: {out_file.name}")

def run():
    """Entry point for the Batch Process."""
    intake = CarrierIntake()
    intake.run()

if __name__ == "__main__":
    # This allows you to still run 'python intake.py' individually
    run()