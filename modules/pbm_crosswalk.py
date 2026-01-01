# Import the factory instance from your client
from utils.ai_client import ai

from utils.config import PATHS

def run():
    module_name = "PBM Crosswalk" # Change per file
    input_file = "pbm_medical_merge.txt" # Change per file
    output_file = "adherence_alerts.json" # Change per file
    
    # 1. Load Data
    try:
        data = (PATHS['input'] / input_file).read_text(encoding="utf-8")
    except FileNotFoundError:
        data = "No data found for this module."

    # 2. System Role & Prompt
    system_role = f"You are a specialized AI in {module_name} for Stop Loss Insurance."
    prompt = f"Link pharmacy drugs to medical diagnostic categories / Identify missing specialty refills for active diagnoses: {data}"

    # 3. AI Call (Matches your new 3-argument signature)
    res = ai.ask(prompt, system_role, True)

    # 4. Save Output
    (PATHS['output'] / output_file).write_text(str(res), encoding="utf-8")