# Stop Loss AI Enterprise Platform

A modular AI-powered workbench designed for Stop Loss underwriting and claims analysis. This platform utilizes Small Language Models (SLMs) to automate 15 specialized clinical and actuarial modules.

## Project Structure

- **data/**: Contains `input/` (source text files) and `output/` (AI-generated reports).
- **modules/**: Core logic for 15 specialized modules (Intake, Gap Finder, SPD Audit, etc.).
- **utils/**: Shared utilities including the model-neutral AI client factory and central config.
- **main.py**: Standard entry point for single-module testing.
- **batch_process.py**: Command-line interface for running the full 15-module portfolio with a progress bar.
- **dashboard.py**: Streamlit-based graphical interface for visual analysis and engine management.

## Installation

1. **Install Python Dependencies:**
   ```bash
   pip install streamlit tqdm ollama openai

2. Setup Local AI Engine (Ollama): Download and pull the required models:
ollama pull llama3.2
ollama pull gemma3

3. Generate Test Data: Run the provided PowerShell script to populate the data/input folder
./generate_test_data.ps1


Usage
1. Graphical Dashboard (Recommended)

Launch the browser-based workbench to run batches and view results visually:
streamlit run dashboard.py
or python -m streamlit run dashboard.py

2. Batch Processing (CLI)

Run the entire portfolio through the terminal with real-time progress tracking:
python batch_process.py

3. File Diagnostic

Verify all required input files exist before running a batch:
python check_files.py

Model Neutrality

This platform is engine-agnostic. To switch between providers (Ollama, LM Studio, or OpenAI), update the AI_CONFIG in utils/config.py or use the sidebar in the Dashboard.

AI_CONFIG = {
    "provider": "ollama",
    "model": "gemma3"
}

Folder Structure
StopLoss_AI_Platform/
├── data/
│   ├── input/              # Source text files (Reports, Bills, SPDs)
│   └── output/             # AI-generated JSON and Markdown reports
├── modules/                # Core AI Logic
│   ├── __init__.py         # Exposes modules for batch processing
│   ├── intake.py
│   ├── gap_finder.py
│   ├── spd_audit.py
│   ├── adjudication.py
│   ├── renewal_narrative.py
│   ├── laser_id.py
│   ├── pbm_crosswalk.py
│   ├── competitor_scan.py
│   ├── trigger_monitor.py
│   ├── fwa_detector.py
│   ├── leakage_analysis.py
│   ├── plan_optimization.py
│   ├── endorsement_gen.py
│   ├── bordereau_gen.py
│   └── nurse_summary.py
├── utils/                  # Shared Internal Tools
│   ├── __init__.py
│   ├── ai_client.py        # Model Neutral Factory (Ollama/OpenAI)
│   └── config.py           # Centralized paths and AI settings
├── main.py                 # Single module test entry point
├── batch_process.py        # CLI Portfolio Runner (with progress bar)
├── dashboard.py            # Streamlit GUI for visual analysis
├── check_files.py          # Pre-flight diagnostic tool
├── generate_test_data.ps1   # PowerShell script to create dummy data
└── README.md               # System documentation and setup guide

Key Components Explained

    modules/: Each of the 15 files contains a run() function. This modularity allows you to update the logic for "Nurse Summary" without touching the "Intake" code.

    utils/ai_client.py: This is the heart of your Model Neutrality. It handles the communication with Gemma 3, Llama 3.2, or cloud APIs.

    data/: By separating input and output, you can easily clear old results or point the system to a new client's folder by changing one line in config.py.

How the Scripts Interact

    config.py defines where the folders are.

    ai_client.py defines which model is "active."

    batch_process.py or dashboard.py loops through the modules/ and tells them to execute using the active model.



Overview
Here is the comprehensive list of the 15 specialized modules integrated into your Stop Loss AI Platform, along with their specific purpose in the underwriting and claims lifecycle.

Portfolio Intake & Auditing

    Intake: Standardizes raw carrier reports and census data into a unified format for processing.

    SPD Audit: Compares Summary Plan Descriptions (SPD) against policy standards to identify coverage discrepancies.

    Gap Finder: Detects "holes" in data by comparing disclosure reports against actual claims feeds.

    Bordereau Gen: Automates the creation of detailed monthly reporting schedules for reinsurers.

Claims & Risk Analysis

    Adjudication: Reviews complex hospital bills to ensure charges align with the plan’s covered benefits and limits.

    Laser ID: Pinpoints high-cost claimants (lasers) that require individual specific deductibles based on historical risk.

    FWA Detector: Scans claims for patterns indicating Fraud, Waste, or Abuse (e.g., upcoding or unbundling).

    Trigger Monitor: Watches for specific "trigger" diagnoses or high-cost events that must be reported to the carrier.

Clinical & Pharmacy Insights

    Nurse Summary: Synthesizes thousands of pages of clinical notes into a concise summary for medical underwriters.

    PBM Crosswalk: Maps pharmacy data (PBM) to medical claims to provide a holistic view of claimant health.

    Leakage Analysis: Identifies when members seek care out-of-network, causing unnecessary plan costs.

Market & Strategy

    Renewal Narrative: Generates the formal document explaining the "why" behind renewal rate changes for the client.

    Competitor Scan: Benchmarks current plan performance against market quotes and industry standards.

    Plan Optimization: Suggests changes to plan design (like deductible shifts) to maximize savings.

    Endorsement Gen: Produces legal amendments and endorsements required to modify active policies.
License

Proprietary - Internal Enterprise Use Only