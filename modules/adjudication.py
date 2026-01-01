# Import the factory instance from your client
from utils.ai_client import ai
from utils.config import PATHS

def run():

    # 1. Load Data
    module_name = "Adjudication" # Change per file
    input_file = "hospital_bill.txt" # Change per file
    output_file = "adjudication_report.json" # Change per file
    try:
        data = (PATHS['input'] / input_file).read_text(encoding="utf-8")
    except FileNotFoundError:
        data = "No data found for this module."

    # 2. System Role & Prompt
    system_role = f"You are a specialized AI in {module_name} for Stop Loss Insurance. Verify hospital bill codes against the Plan Document."
    prompt = f"Identify non-covered personal items or experimental codes: {data}"

    # 3. AI Call (Matches your new 3-argument signature)
    res = ai.ask(prompt, system_role, True)

    # 4. Save Output
    (PATHS['output'] / output_file).write_text(str(res), encoding="utf-8")

    