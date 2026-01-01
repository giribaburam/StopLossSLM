import sys

from utils.ai_client import ai
from utils.config import PATHS, AI_CONFIG

from modules import (
    intake, gap_finder, spd_audit, adjudication, renewal_narrative,
    laser_id, pbm_crosswalk, competitor_scan, trigger_monitor, fwa_detector,
    leakage_analysis, plan_optimization, endorsement_gen, bordereau_gen, nurse_summary
)

def main():
    modules = {
        "1": ("Carrier Intake", intake.run),
        "2": ("Disclosure Gap Finder", gap_finder.run),
        "3": ("SPD Compliance Audit", spd_audit.run),
        "4": ("Claims Adjudication", adjudication.run),
        "5": ("Renewal Narrative", renewal_narrative.run),
        "6": ("Laser Risk ID", laser_id.run),
        "7": ("PBM/Medical Cross-Walk", pbm_crosswalk.run),
        "8": ("Competitor Scan", competitor_scan.run),
        "9": ("Predictive Trigger Monitor", trigger_monitor.run),
        "10": ("FWA Detector", fwa_detector.run),
        "11": ("Network Leakage Analysis", leakage_analysis.run),
        "12": ("Plan Optimization", plan_optimization.run),
        "13": ("Endorsement Generator", endorsement_gen.run),
        "14": ("Bordereau Generator", bordereau_gen.run),
        "15": ("Nurse Case Summary", nurse_summary.run),
        "0": ("Exit", sys.exit)
    }

    while True:
        print("\n--- STOP LOSS AI WORKBENCH ---")
        for k, v in modules.items(): print(f"[{k}] {v[0]}")
        choice = input("\nSelect Module: ")
        if choice in modules: modules[choice][1]()
        else: print("Invalid Choice.")

if __name__ == "__main__":
    main()