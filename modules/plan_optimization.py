# Import the factory instance from your client
from utils.ai_client import ai

from utils.config import PATHS

def run():
    module_name = "Plan Optimization" # Change per file
    input_file = "utilization_stats.txt" # Change per file
    output_file = "optimization_plan.json" # Change per file
    
    # 1. Load Data
    try:
        data = (PATHS['input'] / input_file).read_text(encoding="utf-8")
    except FileNotFoundError:
        data = "No data found for this module."

    # 2. System Role & Prompt
    system_role = f"You are a specialized AI in {module_name} for Stop Loss Insurance."
    prompt = f"Suggest 3 plan design changes to lower employer cost / Suggest deductible levels to minimize total cost of risk.: {data}"

    # 3. AI Call (Matches your new 3-argument signature)
    res = ai.ask(prompt, system_role, True)

    # 4. Save Output
    (PATHS['output'] / output_file).write_text(str(res), encoding="utf-8")