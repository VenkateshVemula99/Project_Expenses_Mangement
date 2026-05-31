"""
Main Expense Tracking Application
Refactored with modular components for data updates and analytics
"""

import streamlit as st
import dd_update
import analytics_tab

# Page configuration
st.set_page_config(
    page_title="Expense Tracking System",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 1em;
    }
    </style>
""", unsafe_allow_html=True)

# Main title
st.markdown("<div class='main-header'>💰 Expense Tracking System</div>", unsafe_allow_html=True)

# Create tabs
tab1, tab2 = st.tabs(["➕ Add/Update Expenses", "📊 Analytics Dashboard"])

# Tab 1: Add/Update Expenses
with tab1:
    st.header("Add or Update Expenses")
    dd_update.render_add_update_form()

# Tab 2: Analytics
with tab2:
    st.header("Expense Analytics")
    analytics_tab.render_analytics()
