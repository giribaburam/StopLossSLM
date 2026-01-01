from pathlib import Path
from utils.config import PATHS

def run_diagnostic():
    # Mapping of Module -> Expected Filename
    required_files = {
        "Intake": "carrier_report.txt",
        "Gap Finder": "disclosure_vs_claims.txt",
        "SPD Audit": "plan_document.txt",
        "Adjudication": "hospital_bill.txt",
        "Renewal Narrative": "group_experience.txt",
        "Laser ID": "claimant_history.txt",
        "PBM Crosswalk": "pbm_medical_merge.txt",
        "Competitor Scan": "market_quotes.txt",
        "Trigger Monitor": "trigger_reports.txt",
        "FWA Detector": "claims_feed.txt",
        "Leakage Analysis": "network_data.txt",
        "Plan Optimization": "utilization_stats.txt",
        "Endorsement Gen": "endorsement_request.txt",
        "Bordereau Gen": "claims_to_file.txt",
        "Nurse Summary": "complex_claimant.txt"
    }

    print("--- PRE-FLIGHT FILE DIAGNOSTIC ---")
    input_dir = PATHS['input']
    missing_count = 0

    for module, filename in required_files.items():
        file_path = input_dir / filename
        if file_path.exists():
            print(f"{module:20} : Found ({filename})")
        else:
            print(f"{module:20} : MISSING ({filename})")
            missing_count += 1

    print("-" * 40)
    if missing_count == 0:
        print("ALL SYSTEMS GO: You are ready to run the Batch Script.")
    else:
        print(f"WARNING: {missing_count} files are missing. Run the PowerShell test data generator first.")

if __name__ == "__main__":
    run_diagnostic()