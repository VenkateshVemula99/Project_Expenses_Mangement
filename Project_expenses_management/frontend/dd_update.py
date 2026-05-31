"""
Data Update Module - Handles expense data submission and updates
"""

import streamlit as st
import requests
from requests.exceptions import ConnectionError, Timeout
from datetime import datetime

API_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 5


@st.cache_data(show_spinner=False)
def fetch_expenses_with_error_handling(date_str):
    """Fetch expenses with proper error handling and connection retry."""
    try:
        response = requests.get(f"{API_URL}/expenses/{date_str}", timeout=REQUEST_TIMEOUT)
        if response.status_code == 200:
            return response.json(), None
        else:
            return [], f"Failed to fetch expenses (Status: {response.status_code})"
    except ConnectionError:
        return [], "❌ Backend server not running. Please ensure the API is started on http://127.0.0.1:8000"
    except Timeout:
        return [], "⏱️ Request timeout. Backend server is taking too long to respond."
    except Exception as e:
        return [], f"Error: {str(e)}"


def submit_expenses(selected_date, expenses_to_submit):
    """Submit expenses to the backend API."""
    try:
        response = requests.post(
            f"{API_URL}/expenses/{selected_date}",
            json=expenses_to_submit,
            timeout=REQUEST_TIMEOUT
        )
        if response.status_code == 200:
            st.success("✅ Expenses saved successfully!")
            st.rerun()
        else:
            st.error(f"Failed to save expenses (Status: {response.status_code})")
    except ConnectionError:
        st.error("❌ Cannot connect to backend server. Is it running?")
    except Timeout:
        st.error("⏱️ Request timeout. Backend server is not responding.")
    except Exception as e:
        st.error(f"Error: {str(e)}")


def render_add_update_form():
    """Render the expense add/update form."""
    selected_date = st.date_input("Enter date", datetime(2024, 8, 1), label_visibility="collapsed")
    existing_expenses, error = fetch_expenses_with_error_handling(str(selected_date))

    if error:
        st.error(error)
    else:
        if existing_expenses:
            st.write(f"Found {len(existing_expenses)} expense(s) for {selected_date}")

    categories = ["rent", "food", "entertainment", "shopping", "other"]
    with st.form("expense_form"):
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]["amount"]
                category = existing_expenses[i]["category"]
                notes = existing_expenses[i]["notes"]
            else:
                amount = 0.0
                category = "shopping"
                notes = ""

            # Ensure category is valid, default to "other" if not in list
            if category not in categories:
                category = "other"

            col1, col2, col3 = st.columns(3)

            with col1:
                st.text("Amount")
            with col2:
                st.text("Category")
            with col3:
                st.text("Notes")

            with col1:
                st.number_input("Amount", min_value=0.0, step=1.0, value=amount, key=f"amount_{i}", label_visibility="collapsed")
            with col2:
                st.selectbox(label="Category", options=categories, index=categories.index(category), key=f"category_{i}", label_visibility="collapsed")
            with col3:
                st.text_input(label="Notes", value=notes, key=f"notes_{i}", label_visibility="collapsed")

        submit_button = st.form_submit_button("Submit")
        if submit_button:
            expenses_to_submit = []
            for j in range(5):
                amount_val = st.session_state.get(f"amount_{j}", 0.0)
                category_val = st.session_state.get(f"category_{j}", "shopping")
                notes_val = st.session_state.get(f"notes_{j}", "")

                if amount_val > 0:
                    expenses_to_submit.append({
                        "expense_date": str(selected_date),
                        "amount": amount_val,
                        "category": category_val,
                        "notes": notes_val
                    })

            submit_expenses(selected_date, expenses_to_submit)
