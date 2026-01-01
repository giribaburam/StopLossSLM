import os
import sys
from pathlib import Path
from tqdm import tqdm

# --- 1. PROJECT ANCHORING ---
# This line finds the root folder and tells Python to look there for imports
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

# --- 2. ABSOLUTE IMPORTS ---
from utils.config import PATHS, AI_CONFIG
from utils.ai_client import ai_factory as ai
import modules.intake
import modules.gap_finder
import modules.spd_audit
import modules.adjudication
import modules.renewal_narrative, modules.laser_id
import modules.pbm_crosswalk, modules.competitor_scan, modules.trigger_monitor
import modules.fwa_detector, modules.leakage_analysis, modules.plan_optimization
import modules.endorsement_gen, modules.bordereau_gen, modules.nurse_summary

# List of modules to execute
all_modules = [
    modules.intake, modules.gap_finder, modules.spd_audit, 
    modules.adjudication, modules.renewal_narrative, modules.laser_id, 
    modules.pbm_crosswalk, modules.competitor_scan, modules.trigger_monitor, 
    modules.fwa_detector, modules.leakage_analysis, modules.plan_optimization, 
    modules.endorsement_gen, modules.bordereau_gen, modules.nurse_summary
]

def run_all():
    print("--- STARTING BATCH PROCESS ---")
    print(f"Scanning Input Directory: {PATHS['input']}")
    print(f"Engine: {AI_CONFIG['provider'].upper()} | Model: {AI_CONFIG['model']}")
    
    success_count = 0
    fail_count = 0

    # Wrap the list in tqdm for a progress bar
    # 'desc' is the label, 'unit' defines the label for each step
    pbar = tqdm(all_modules, desc="Overall Progress", unit="module", ncols=100, file=sys.stdout)

    for module in pbar:
        module_name = module.__name__.split('.')[-1]
        
        # Update the description to show the CURRENT module being worked on
        pbar.set_description(f"Processing: {module_name}")
        
        try:
            # The module internally uses the 'ai' instance from utils.ai_client
            module.run()
            print("SUCCESS")
            success_count += 1
        except Exception as e:
            print(f"FAILED")
            print(f"   Error details: {e}")
            fail_count += 1

    print("-" * 40)
    print(f"BATCH COMPLETE")
    print(f"Successful: {success_count}")
    print(f"Failed:     {fail_count}")
    print(f"Results are in: {PATHS['output']}")

if __name__ == "__main__":
    run_all()