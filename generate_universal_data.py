import pandas as pd
import os
from pathlib import Path
from fpdf import FPDF

# Setup dynamic path resolution
INPUT_DIR = Path("data/input")
INPUT_DIR.mkdir(parents=True, exist_ok=True)

def log_gen(fmt, name):
    print(f"Generated {fmt:5} : {name}")

# --- 1. THE CARRIER (CSV) ---
def gen_carrier_csv():
    filename = "BCBS_GLOBAL_EXTRACT_2025.csv"
    data = {
        "MBR_ID": ["EE101", "EE101", "SP202", "CH303"],
        "CLAIM_TYPE": ["MED", "MED", "MED", "NICU"],
        "SERVICE_DATE": ["2025-01-10", "2025-01-15", "2025-02-01", "2025-03-01"],
        "ICD10": ["N18.6", "N18.6", "C34.9", "P07.21"],
        "BILLED": [15000, 15000, 85000, 250000],
        "PAID": [9200, 9200, 62000, 195000]
    }
    pd.DataFrame(data).to_csv(INPUT_DIR / filename, index=False)
    log_gen("CSV", filename)

# --- 2. THE TPA (Excel) ---
def gen_tpa_excel():
    filename = "Meritain_Acme_Monthly_Claims.xlsx"
    header_junk = [["REPORT: PAID CLAIMS"], ["CLIENT: ACME CORP"], [""]]
    actual_data = [
        ["Patient", "Relation", "Diagnosis", "Total Billed", "Net Paid"],
        ["John Doe", "Employee", "ESRD", 30000, 18400],
        ["Jane Smith", "Spouse", "Oncology", 85000, 62000],
        ["SUBTOTAL", "", "", 115000, 80400],
        ["Baby Blue", "Dependent", "NICU", 250000, 195000],
        ["GRAND TOTAL", "", "", 365000, 275400]
    ]
    df = pd.DataFrame(header_junk + actual_data)
    df.to_excel(INPUT_DIR / filename, index=False, header=False, engine='openpyxl')
    log_gen("XLSX", filename)

# --- 3. THE BROKER (Actual Binary PDF) ---
def gen_broker_pdf():
    filename = "Marsh_Acme_Renewal_Briefing.pdf"
    pdf = FPDF()
    pdf.set_margins(10, 10, 10) # Left, Top, Right margins in mm
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "OFFICIAL RENEWAL BRIEF - MARSH MCLENNAN", ln=True, align="C")
    pdf.ln(5)
    
    # Body Text
    pdf.set_font("Helvetica", "", 12)
    content = [
        "Group: Acme Manufacturing | Policy Year: 2026",
        "",
        "Executive Summary:",
        "We have identified two major 'Shock Claimants' impacting the 12/12 contract.",
        "",
        "1. Claimant ID EE101:",
        "   Diagnosed with End Stage Renal Disease. YTD Spend: $18,400.",
        "   Expected to persist at $8k/month.",
        "",
        "2. Claimant ID CH303:",
        "   Premature birth (NICU). Current spend $195k.",
        "   Note: Still inpatient as of report date.",
        "",
        "Recommendation:",
        "Apply a $75k 'Laser' to CH303 to mitigate premium increase."
    ]
    
    # Using wrapmode="CHAR" is the ultimate 'fail-safe' for this exception
    for line in content:
        pdf.multi_cell(pdf.epw, 10, line, wrapmode="CHAR")
        
    pdf.output(str(INPUT_DIR / filename))
    log_gen("PDF", filename)

if __name__ == "__main__":
    print("--- STARTING UNIVERSAL DATA GENERATION ---")
    gen_carrier_csv()
    gen_tpa_excel()
    gen_broker_pdf()
    print("\nSuccess: All formats (CSV, XLSX, PDF) are now in data/input/")