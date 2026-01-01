# Ensure the input directory exists
$InputPath = "data/input"
if (!(Test-Path $InputPath)) { New-Item -ItemType Directory -Path $InputPath }

Write-Host "Generating 15 Test Files for Stop Loss AI Workbench..." -ForegroundColor Cyan

# 1. Intake
@"
CLAIMS LOG: Q4 2025
CLAIMANT_ID: EE-100 | PAID: $125,000 | DIAG: Chronic Kidney Disease
CLAIMANT_ID: SP-200 | PAID: $85,000  | DIAG: Major Depressive Disorder
"@ | Out-File -FilePath "$InputPath/carrier_report.txt" -Encoding utf8

# 2. Gap Finder
@"
DISCLOSURE FORM: No high-cost claimants reported.
CLAIMS FEED: Claimant EE-999 has paid claims of $150,000 for Oncology.
"@ | Out-File -FilePath "$InputPath/disclosure_vs_claims.txt" -Encoding utf8

# 3. SPD Audit
@"
SECTION 12: EXCLUSIONS
- Experimental procedures are excluded.
- NOTE: Gene therapy is covered up to $2M if FDA approved.
POLICY OVERLAP: Reinsurance excludes all Gene Therapy.
"@ | Out-File -FilePath "$InputPath/plan_document.txt" -Encoding utf8

# 4. Adjudication
@"
HOSPITAL BILL: UB-04
PROCEDURE: Appendectomy
LINE ITEM: Guest Bed for Spouse - $250.00
LINE ITEM: Aromatherapy Kit - $150.00
"@ | Out-File -FilePath "$InputPath/hospital_bill.txt" -Encoding utf8

# 5. Renewal Narrative
@"
GROUP: Acme Corp
LOSS RATIO: 112%
LARGE CLAIMS: 3 claimants over $100k.
TREND: Pharmacy spend increased 22% due to Specialty Rx.
"@ | Out-File -FilePath "$InputPath/group_experience.txt" -Encoding utf8

# 6. Laser ID
@"
CLAIMANT: EE-77 | AGE: 45
HISTORY: Jan-Mar $45k spend for Dialysis.
PROGNOSIS: Permanent condition, requires 3x weekly treatment.
"@ | Out-File -FilePath "$InputPath/claimant_history.txt" -Encoding utf8

# 7. PBM Crosswalk
@"
DIAGNOSIS: Multiple Sclerosis (EE-123)
PBM LOG: No refills for Copaxone in the last 90 days.
"@ | Out-File -FilePath "$InputPath/pbm_medical_merge.txt" -Encoding utf8

# 8. Competitor Scan
@"
INCUMBENT: $45.00 PEPM | 12/12 Contract | $50k Deductible
OUR PROPOSAL: $42.00 PEPM | 24/12 Contract | $50k Deductible
"@ | Out-File -FilePath "$InputPath/market_quotes.txt" -Encoding utf8

# 9. Trigger Monitor
@"
URGENT NOTIFICATION:
Claimant SP-55 listed for Liver Transplant at Mayo Clinic.
Estimated Cost: $600,000.
"@ | Out-File -FilePath "$InputPath/trigger_reports.txt" -Encoding utf8

# 10. FWA Detector
@"
PROVIDER: City Surgery
CLAIM 1: CPT 47562 (Gallbladder removal) - $12,000
CLAIM 2: CPT 47562 (Same date/patient) - $12,000
"@ | Out-File -FilePath "$InputPath/claims_feed.txt" -Encoding utf8

# 11. Network Leakage
@"
EE-55 | Out-of-Network Hospital | Paid: $50,000
Note: In-Network rate for same zip code is $18,000.
"@ | Out-File -FilePath "$InputPath/network_data.txt" -Encoding utf8

# 12. Plan Optimization
@"
ER VISITS: 200 (Copay $50)
URGENT CARE: 10 (Copay $50)
Total Plan Cost: $800k in ER claims.
"@ | Out-File -FilePath "$InputPath/utilization_stats.txt" -Encoding utf8

# 13. Endorsement Gen
@"
REQUEST: Add 'Green Energy LLC' as a subsidiary effective 01/01/2026.
Policy: SL-100. All terms same.
"@ | Out-File -FilePath "$InputPath/endorsement_request.txt" -Encoding utf8

# 14. Bordereau Gen
@"
RETENTION: $250,000
CLAIMANT A: Total Paid $350,000
CLAIMANT B: Total Paid $100,000
"@ | Out-File -FilePath "$InputPath/claims_to_file.txt" -Encoding utf8

# 15. Nurse Summary
@"
PATIENT: CH-9 | Neonatal Intensive Care
30 days in NICU, Grade III Intraventricular Hemorrhage.
Complex needs for discharge.
"@ | Out-File -FilePath "$InputPath/complex_claimant.txt" -Encoding utf8

Write-Host "All test data generated in data/input!" -ForegroundColor Green