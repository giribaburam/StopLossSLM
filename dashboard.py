import utils.ai_client  # Import the module so we can change its variables
from utils.ai_client import get_ai_client  # Import the function so we can use it
import streamlit as st
import json
import os
from pathlib import Path
from utils.ai_client import get_ai_client, ai
from utils.config import PATHS, AI_CONFIG
import modules
import re # JSON Robustness


def clean_json_string(raw_content):
    """Removes markdown backticks and whitespace from AI responses."""
    # This regex finds text inside ```json {data} ``` or ``` {data} ```
    clean_text = re.sub(r"```(?:json)?\n?([\s\S]*?)\n?```", r"\1", raw_content)
    return clean_text.strip()

# 1. Page Configuration
st.set_page_config(page_title="Stop Loss AI Workbench", layout="wide")

# 2. Sidebar: Model Neutrality Controls
st.sidebar.header("AI Engine Settings")

# Allow live switching of providers
provider = st.sidebar.selectbox(
    "Provider", 
    ["ollama", "lm_studio", "openai"], 
    index=["ollama", "lm_studio", "openai"].index(AI_CONFIG["provider"])
)

model_name = st.sidebar.text_input("Model Name", value=AI_CONFIG["model"])

if st.sidebar.button("Update Engine"):
    # 1. Create a new client instance
    new_client = get_ai_client(provider, model_name)
    
    # 2. Update the global 'ai' variable inside the utils.ai_client module
    utils.ai_client.ai = new_client

    # 3. CRITICAL: Update the factory's internal clients so modules like Intake 
    # start using the new model too!
    utils.ai_client.ai_factory.llm = new_client
    utils.ai_client.ai_factory.slm = new_client # Or keep local if preferred
    
    st.sidebar.success(f"Engine updated to {provider.upper()} | Model: {model_name}")

st.sidebar.markdown("---")

# 3. Main Interface
st.title("Stop Loss AI Enterprise Workbench")

# Organize workflow into tabs
tabs = st.tabs(["Batch Runner", "Results Viewer", "File Diagnostic"])

with tabs[0]:
    st.header("Execute Portfolio Batch")
    st.write("Run all 15 modules sequentially using the current AI engine.")
    
    if st.button("Start Full Batch Processing"):
        all_modules = [
            modules.intake, modules.gap_finder, modules.spd_audit, 
            modules.adjudication, modules.renewal_narrative, modules.laser_id, 
            modules.pbm_crosswalk, modules.competitor_scan, modules.trigger_monitor, 
            modules.fwa_detector, modules.leakage_analysis, modules.plan_optimization, 
            modules.endorsement_gen, modules.bordereau_gen, modules.nurse_summary
        ]
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, module in enumerate(all_modules):
            # Extract module name for display
            m_name = module.__name__.split('.')[-1]
            status_text.text(f"Currently processing: {m_name}")
            
            try:
                module.run()
            except Exception as e:
                st.error(f"Error in module {m_name}: {str(e)}")
            
            # Update progress
            progress_bar.progress((i + 1) / len(all_modules))
            
        status_text.text("Batch processing complete.")
        st.success("All reports have been generated in the output folder.")

with tabs[1]:
    st.header("Analysis Results")
    # List all files in the output directory
    output_files = list(PATHS['output'].glob("*.*"))
    
    if not output_files:
        st.info("No output files found. Please run a batch process to generate data.")
    else:
        selected_file = st.selectbox("Select a report to view:", [f.name for f in output_files])
        file_path = PATHS['output'] / selected_file
        
        try:
            content = file_path.read_text(encoding="utf-8")
            
            # Display based on format
            if selected_file.endswith(".json"):
                # Clean the content before parsing
                sanitized_content = clean_json_string(content)
                data = json.loads(sanitized_content)
                st.json(data)
            else:
                st.markdown(content)
        except Exception as e:
            st.error(f"Could not read file: {e}")
            st.code(content) # Show raw content to debug

with tabs[2]:
    st.header("Input File Diagnostic")
    st.write("Verification of required test data in the input directory.")
    
    required_files = [
        "carrier_report.txt", "disclosure_vs_claims.txt", "plan_document.txt",
        "hospital_bill.txt", "group_experience.txt", "claimant_history.txt",
        "pbm_medical_merge.txt", "market_quotes.txt", "trigger_reports.txt",
        "claims_feed.txt", "network_data.txt", "utilization_stats.txt",
        "endorsement_request.txt", "claims_to_file.txt", "complex_claimant.txt"
    ]
    
    for f in required_files:
        file_exists = (PATHS['input'] / f).exists()
        if file_exists:
            st.write(f"Verified: {f}")
        else:
            st.write(f"Missing: {f}")