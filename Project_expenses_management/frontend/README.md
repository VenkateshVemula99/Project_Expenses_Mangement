# Expense Tracking System - Frontend

## 🎯 Quick Start

### Prerequisites
- Python 3.8+
- Backend API running on `http://127.0.0.1:8000`

### Installation
```bash
# Install dependencies
pip install streamlit plotly pandas requests

# Run the application
streamlit run app.py
```

The app will open at: `http://localhost:8501`

---

## 📚 Module Guide

### **app.py** - Main Application
The entry point that:
- Configures Streamlit page settings
- Creates two main tabs
- Imports and delegates to specialized modules

### **dd_update.py** - Add/Update Expenses
Functions:
- `fetch_expenses_with_error_handling()` - Get expenses for a date
- `submit_expenses()` - Submit new/updated expenses
- `render_add_update_form()` - Render the expense form

### **analytics_tab.py** - Analytics Dashboard
Functions:
- `fetch_analytics_data()` - Get analytics from API
- `process_analytics_data()` - Convert to DataFrame
- `render_analytics()` - Display full analytics dashboard

---

## 🎨 Features

### Tab 1: Add/Update Expenses
- Date picker
- 5 expense entry fields per date
- Categories: rent, food, entertainment, shopping, other
- Notes field for each expense
- Form validation

### Tab 2: Analytics Dashboard
- Date range selector (default: 30 days)
- **6+ Chart Types:**
  1. Pie Chart
  2. Donut Chart
  3. Vertical Bar Chart
  4. Horizontal Bar Chart
  5. Scatter Plot
  6. Percentage Distribution Bar
  7. Data Table

- **Key Metrics:**
  - Total Spent
  - Average per Category
  - Highest Category
  - Min/Max Expenses
  - Category Count

---

## 🔗 API Integration

**Base URL:** `http://127.0.0.1:8000`

### Endpoints Used:
1. `GET /expenses/{date}` - Fetch expenses
2. `POST /expenses/{date}` - Submit expenses
3. `POST /analytics/` - Get analytics

---

## ⚙️ Configuration

### API Settings (in each module)
```python
API_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 5  # seconds
```

### Streamlit Config (in app.py)
```python
st.set_page_config(
    page_title="Expense Tracking System",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

---

## 🚨 Troubleshooting

### "Backend server not running"
- Start the backend API: `python -m uvicorn server:app --reload`
- Check if it's running on `http://127.0.0.1:8000`

### "No data found for date range"
- Ensure expenses exist in the database
- Check date range selection
- Verify database connection

### Import Errors
- Install missing dependencies: `pip install streamlit plotly pandas requests`

---

## 💡 Tips

- Use the date selector to pick a specific date
- Select date range for analytics (default: last 30 days)
- Hover over charts for detailed information
- Charts are interactive (zoom, pan, download as PNG)
- Currency is displayed in ₹ (Rupees)

---

## 📝 Notes

- All API calls have timeout protection (5 seconds)
- Errors are displayed as user-friendly messages
- Streamlit caching improves performance
- Charts update when date range changes
- Form automatically loads existing expenses

---

## 📞 Support

For issues or questions, check:
1. Backend API logs
2. Streamlit console output
3. Browser developer console
4. Database connection status

---
