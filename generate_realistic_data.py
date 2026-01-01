import os
from pathlib import Path

# Setup dynamic path resolution
INPUT_DIR = Path("data/input")
INPUT_DIR.mkdir(parents=True, exist_ok=True)

def write_file(filename, content):
    """Writes content to a file in the input directory and logs progress."""
    with open(INPUT_DIR / filename, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"Generated: {filename}")

# --- PILLAR 1: UNDERWRITING & SALES INTELLIGENCE ---

# 01. Carrier Intake
carrier_report = """
REPORT: PREMIER LOGISTICS Q3 2025 PAID CLAIMS
MBR_ID | REL | DOS_START  | ICD10_DX | BILLED     | PAID       | PROVIDER
EE-101 | EE  | 08/12/2025 | N18.6    | 15,000.00  | 9,200.00   | METRO DIALYSIS
SP-202 | SP  | 09/01/2025 | C34.9    | 45,000.00  | 31,000.00  | CITY ONCOLOGY
CH-303 | CH  | 09/15/2025 | E11.9    | 1,200.00   | 850.00     | CENTRAL CLINIC
"""

# 02. Disclosure Gap Finder
disclosure_vs_claims = """
[UNDERWRITING DISCLOSURE FORM - SIGNED 01/01/2025]
Reported High-Cost Claimants: NONE
Reported Pendings: NONE

[ACTUAL CLAIMS ADVICE - AS OF 10/2025]
Claimant EE-505 (Age 42) has incurred $142,000 in claims for Hemophilia (DX: D66).
Note: This condition is chronic and was present prior to the disclosure date but not reported.
"""

# 06. Laser Risk ID
claimant_history = """
CLAIMANT: EE-77 | AGE: 48 | DX: J44.9 (COPD)
HISTORY: 
02/2025: Inpatient admission (3 days) for acute exacerbation.
06/2025: ER visit for respiratory distress.
08/2025: Maintenance meds increased; home oxygen therapy initiated.
PROGNOSIS: High risk for readmission. Actuarial recommendation: $75,000 Specific Laser.
"""

# 08. Competitor Scan
market_quotes = """
INCUMBENT CARRIER: 
Premium: $142.00 PEPM | Aggregating Specific: $100,000 | Contract: 12/12

COMPETITOR QUOTE (CARRIER B):
Premium: $138.50 PEPM | Aggregating Specific: $125,000 | Contract: 15/12
Note: Competitor has a more restrictive 'Experimental' definition.
"""

# 12. Plan Optimization
utilization_stats = """
CURRENT DESIGN: $2,500 Deductible / 80% Coinsurance
MEMBER IMPACT: 65% of the census reaches the $2,500 Out-of-Pocket limit by August.
MODELING: Increasing Deductible to $3,500 would reduce fixed premiums by 8.4% 
while only impacting 12% of the member population significantly.
"""

# --- PILLAR 2: CLAIMS INTEGRITY & COST CONTAINMENT ---

# 04. Adjudication Scrub
hospital_bill = """
FACILITY: NORTHSHORE SURGICAL | UB-04 BILLING
REV 0111: Room & Board - $15,000.00
REV 0250: Pharmacy - $8,200.00
REV 0940: LUXURY SUITE UPGRADE - $2,500.00 (FLAG: NON-COVERED)
REV 0991: CONCIERGE MEDICAL FEE - $1,500.00 (FLAG: NON-COVERED)
TOTAL CHARGES: $27,200.00
"""

# 10. FWA Detector
claims_feed = """
NPI: 1234567890 (DR. SMITH) | PATIENT: EE-10
10/01/2025: CPT 99214 (Level 4 Office Visit) - $250.00
10/01/2025: CPT 99214 (Level 4 Office Visit) - $250.00 (DUPLICATE)
10/01/2025: CPT 99214 (Level 4 Office Visit) - $250.00 (TRIPLICATE)
PATTERN ALERT: Potential duplicate billing detected for same service date.
"""

# 11. Network Leakage
network_data = """
MEMBER: EE-40 | ZIP: 60601 (Chicago)
SERVICE: Knee MRI | PROVIDER: OUT-OF-NETWORK IMAGING | PAID: $3,200.00
AVAILABLE IN-NETWORK: CHICAGO RADIOLOGY (1.2 miles away) | AVG COST: $950.00
LEAKAGE IMPACT: $2,250.00 lost savings.
"""

# 07. PBM Cross-Walk
pbm_medical_merge = """
MEDICAL DATA: MBR-12 diagnosed with I10 (Essential Hypertension).
PHARMACY DATA: Zero claims for antihypertensives (Lisinopril, etc.) in 6 months.
CLINICAL GAP: Member is diagnosed but medically non-adherent. High risk for stroke.
"""

# --- PILLAR 3: CLINICAL RISK & CASE MANAGEMENT ---

# 09. Predictive Triggers
trigger_reports = """
TRIGGER ALERT: NEW NICU ADMISSION
PATIENT: CH-99 (Dependent) | DX: P07.02 (Extremely Low Birth Weight)
CURRENT STATUS: Level IV NICU. 
ESTIMATED COST: $15,000 per day. Projected total: $650,000+.
"""

# 15. Nurse One-Sheet
complex_claimant = """
CLINICAL REVIEW: SP-44 (Age 55)
DIAGNOSIS: Stage III Pancreatic Cancer (C25.9).
SUMMARY: Currently undergoing FOLFIRINOX chemotherapy. 
Frequent hospitalizations for neutropenic fever. 
Social Work involved for home health coordination.
"""

# 05. Renewal Narrative
group_experience = """
GROUP: GLOBAL TECH INC | RENEWAL DATE: 01/01/2026
EXPERIENCE: 118% Paid-to-Premium Ratio.
DRIVERS: One $450k NICU claim and two $100k+ Dialysis claimants.
NARRATIVE: A 15.5% increase is required to offset high-cost chronic persistence.
"""

# --- PILLAR 4: OPERATIONS & COMPLIANCE ---

# 03. SPD Compliance
plan_document = """
STOP LOSS POLICY: Reimburses "Medically Necessary" transplants only.
SPD LANGUAGE: "The plan covers all transplants if requested by the patient's PCP."
RISK: SPD is significantly broader than Stop Loss policy. Employer has exposure.
"""

# 13. Endorsement Gen
endorsement_request = """
TO: Underwriting | FROM: Broker Services
RE: Policy SL-8890 (Acme Corp)
Please add the 'Midwest Sales Office' subsidiary to the schedule of covered locations.
Effective: 12/01/2025. Census attached.
"""

# 14. Bordereau Filing
claims_to_file = """
GROUP: ABC LOGISTICS | SPECIFIC DEDUCTIBLE: $100,000
MBR_01: Total Paid $150,000 | EXCESS: $50,000
MBR_02: Total Paid $112,000 | EXCESS: $12,000
TOTAL REIMBURSEMENT REQUEST: $62,000
"""

# --- EXECUTION ---

if __name__ == "__main__":
    print("--- STARTING DATA GENERATION ---")
    
    # Pillar 1
    write_file("carrier_report.txt", carrier_report)
    write_file("disclosure_vs_claims.txt", disclosure_vs_claims)
    write_file("claimant_history.txt", claimant_history)
    write_file("market_quotes.txt", market_quotes)
    write_file("utilization_stats.txt", utilization_stats)
    
    # Pillar 2
    write_file("hospital_bill.txt", hospital_bill)
    write_file("claims_feed.txt", claims_feed)
    write_file("network_data.txt", network_data)
    write_file("pbm_medical_merge.txt", pbm_medical_merge)
    
    # Pillar 3
    write_file("trigger_reports.txt", trigger_reports)
    write_file("complex_claimant.txt", complex_claimant)
    write_file("group_experience.txt", group_experience)
    
    # Pillar 4
    write_file("plan_document.txt", plan_document)
    write_file("endorsement_request.txt", endorsement_request)
    write_file("claims_to_file.txt", claims_to_file)
    
    print("\nAll 15 Test Scenarios Ready.")