from utils.config import PATHS
from utils.ai_client import ai

def run():
    # 1. Load the data
    input_file = PATHS['input'] / "carrier_report.txt"
    raw_data = input_file.read_text(encoding="utf-8")
    
    # 2. Define the System Role (Now required by the Provider Factory)
    system_role = (
        "You are an expert medical insurance intake specialist. "
        "Your task is to extract structured data from raw carrier reports. "
        "Always respond in valid JSON format."
    )
    
    # 3. Define the Prompt
    prompt = f"Extract claimant ID, Total Paid, and Diagnosis to JSON from this text: {raw_data}"
    
    # 4. Call the AI with all 3 required arguments
    # format: ask(prompt, system_role, is_json)
    res = ai.ask(prompt, system_role, True)
    
    # 5. Save the result
    output_file = PATHS['output'] / "intake_results.json"
    output_file.write_text(str(res), encoding="utf-8")