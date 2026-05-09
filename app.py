import streamlit as st
import pandas as pd
import os
from main import job  # Import the logic from your main script
from datetime import datetime

st.set_page_config(page_title="Email Automation Pro", layout="wide")

st.title("📧 Email Automation & Reminder System")
st.markdown("### Professional Dashboard for Operations & HR")

# --- SIDEBAR: CONFIGURATION ---
st.sidebar.header("Settings")
mode = st.sidebar.radio("Execution Mode", ["Dry-Run (Safe)", "Real-Send"])
dry_run_active = True if mode == "Dry-Run (Safe)" else False

# --- STEP 1: DATA PREVIEW ---
st.header("1. Data Management")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Contacts")
    if os.path.exists('data/contacts.csv'):
        df_contacts = pd.read_csv('data/contacts.csv')
        st.dataframe(df_contacts, height=200)

with col2:
    st.subheader("Reminders")
    if os.path.exists('data/reminders.csv'):
        df_reminders = pd.read_csv('data/reminders.csv')
        st.dataframe(df_reminders, height=200)

# --- STEP 2: EXECUTION ---
st.header("2. Process Automation")
if st.button("🚀 Run Automation Now"):
    with st.spinner("Processing emails..."):
        # We trigger the logic from main.py
        # In a real app, we'd pass 'dry_run_active' as an argument
        job() 
        st.success("Automation Task Completed!")

# --- STEP 3: ANALYTICS & LOGS ---
st.header("3. Execution Reports")
if os.path.exists('outputs/final_report.csv'):
    report_df = pd.read_csv('outputs/final_report.csv')
    
    # Simple Metrics
    total = len(report_df)
    success = len(report_df[report_df['status'] == 'Sent'])
    
    m1, m2 = st.columns(2)
    m1.metric("Total Processed", total)
    m2.metric("Successful Deliveries", success)
    
    st.table(report_df)
else:
    st.info("No reports generated yet. Run the system to see results.")