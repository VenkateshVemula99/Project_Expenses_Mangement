# Application Architecture

## 🏗️ Project Structure

```
frontend/
├── app.py                          # Main entry point (46 lines)
│   ├── Imports: streamlit
│   ├── Imports: dd_update
│   ├── Imports: analytics_tab
│   ├── Page configuration
│   └── Tab routing
│
├── dd_update.py                    # Data Update Module (108 lines)
│   ├── fetch_expenses_with_error_handling()
│   ├── submit_expenses()
│   └── render_add_update_form()
│
├── analytics_tab.py                # Analytics Module (290+ lines)
│   ├── fetch_analytics_data()
│   ├── process_analytics_data()
│   ├── render_analytics()
│   ├── Pie Chart
│   ├── Donut Chart
│   ├── Vertical Bar Chart
│   ├── Horizontal Bar Chart
│   ├── Scatter Plot
│   ├── Percentage Distribution
│   ├── Data Table
│   └── Metrics Cards
│
├── Documentation Files
│   ├── README.md
│   ├── COMPLETE_GUIDE.md
│   ├── ANALYTICS_FEATURES.md
│   ├── IMPORTS_GUIDE.md
│   ├── INDEX.md
│   └── ARCHITECTURE.md (this file)
│
└── Legacy
    └── add_update_tab.py          # Can be removed
```

---

## 🔄 Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                  STREAMLIT FRONTEND                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────────┐         ┌──────────────────┐        │
│  │   TAB 1          │         │   TAB 2          │        │
│  │ Add/Update       │         │ Analytics        │        │
│  │ Expenses         │         │ Dashboard        │        │
│  └────────┬─────────┘         └────────┬─────────┘        │
│           │                           │                   │
│           ▼                           ▼                   │
│  ┌─────────────────────┐     ┌──────────────────┐        │
│  │  dd_update.py       │     │ analytics_tab.py │        │
│  │                     │     │                  │        │
│  │ - Fetch expenses    │     │ - Fetch analytics│        │
│  │ - Submit expenses   │     │ - Process data   │        │
│  │ - Render form       │     │ - Create charts  │        │
│  └────────┬────────────┘     └────────┬─────────┘        │
│           │                           │                   │
└───────────┼───────────────────────────┼───────────────────┘
            │                           │
            ▼                           ▼
   ┌──────────────────────────────────────────┐
   │      FASTAPI BACKEND (server.py)         │
   ├──────────────────────────────────────────┤
   │                                          │
   │  GET  /expenses/{date}                   │
   │  POST /expenses/{date}                   │
   │  POST /analytics/                        │
   │                                          │
   └────────────────┬─────────────────────────┘
                    │
                    ▼
        ┌──────────────────────────┐
        │  MySQL Database          │
        │  (expense_manager)       │
        │                          │
        │  - expenses table        │
        │  - date indexed          │
        │  - category breakdown    │
        └──────────────────────────┘
```

---

## 📊 Module Responsibilities

### app.py (Orchestration Layer)
**Responsibility:** App initialization and routing

**Functions:**
- Configure Streamlit page
- Create tab interface
- Import and delegate modules
- Apply custom styling

**Dependencies:**
- streamlit

**Calls:**
- `dd_update.render_add_update_form()`
- `analytics_tab.render_analytics()`

---

### dd_update.py (Data Management Layer)
**Responsibility:** Handle expense data operations

**Functions:**

1. **fetch_expenses_with_error_handling(date_str)**
   ```
   Input:  date string (YYYY-MM-DD)
   Output: (expenses_list, error_message)
   API:    GET /expenses/{date}
   ```

2. **submit_expenses(selected_date, expenses_to_submit)**
   ```
   Input:  date, expense list
   Output: success/error message display
   API:    POST /expenses/{date}
   ```

3. **render_add_update_form()**
   ```
   Input:  None (uses Streamlit state)
   Output: UI form display
   Purpose: Render complete expense form
   ```

**Dependencies:**
- streamlit
- requests
- datetime

**Error Handling:**
- ConnectionError
- Timeout
- Generic Exception

---

### analytics_tab.py (Analytics & Visualization Layer)
**Responsibility:** Data analysis and visualization

**Functions:**

1. **fetch_analytics_data(start_date, end_date)**
   ```
   Input:  start_date, end_date
   Output: (analytics_dict, error_message)
   API:    POST /analytics/
   ```

2. **process_analytics_data(data)**
   ```
   Input:  raw analytics dict
   Output: pandas DataFrame
   Process: Extract categories, amounts, percentages
   ```

3. **render_analytics()**
   ```
   Input:  None (uses Streamlit state)
   Output: Complete analytics dashboard
   Components:
   - Date range selector
   - Metrics cards (3)
   - Charts (6+)
   - Data table
   - Summary statistics
   ```

**Visualizations:**
- Pie Chart
- Donut Chart
- Vertical Bar Chart
- Horizontal Bar Chart
- Scatter Plot
- Percentage Distribution
- Data Table

**Dependencies:**
- streamlit
- requests
- pandas
- plotly.express
- plotly.graph_objects
- datetime

---

## 🔌 API Integration

### Backend URL
```python
API_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 5  # seconds
```

### Endpoints

#### 1. GET /expenses/{date}
**Used By:** dd_update.fetch_expenses_with_error_handling()

**Request:**
```
GET http://127.0.0.1:8000/expenses/2024-08-15
```

**Response (Success):**
```json
[
  {
    "expense_date": "2024-08-15",
    "amount": 500,
    "category": "food",
    "notes": "lunch"
  },
  {
    "expense_date": "2024-08-15",
    "amount": 100,
    "category": "entertainment",
    "notes": "movie"
  }
]
```

**Response (Empty):**
```json
[]
```

**Error Handling:**
- Status != 200: Return error message
- Connection Error: Backend not running
- Timeout: Backend slow to respond

---

#### 2. POST /expenses/{date}
**Used By:** dd_update.submit_expenses()

**Request:**
```
POST http://127.0.0.1:8000/expenses/2024-08-15
Content-Type: application/json

[
  {
    "expense_date": "2024-08-15",
    "amount": 500,
    "category": "food",
    "notes": "lunch"
  }
]
```

**Response (Success):**
```json
{"message": "Expenses updated successfully"}
```

**Error Handling:**
- Connection Error: Cannot connect
- Timeout: Server not responding
- Status != 200: Save failed

---

#### 3. POST /analytics/
**Used By:** analytics_tab.fetch_analytics_data()

**Request:**
```
POST http://127.0.0.1:8000/analytics/
Content-Type: application/json

{
  "start_date": "2024-07-15",
  "end_date": "2024-08-15"
}
```

**Response (Success):**
```json
{
  "rent": {
    "total": 10000,
    "percentage": 45.45
  },
  "food": {
    "total": 5000,
    "percentage": 22.73
  },
  "entertainment": {
    "total": 2000,
    "percentage": 9.09
  },
  "shopping": {
    "total": 3000,
    "percentage": 13.64
  },
  "other": {
    "total": 1000,
    "percentage": 4.55
  }
}
```

**Response (No Data):**
```json
{}
```

---

## 🎨 UI Component Hierarchy

```
app.py
│
├── Streamlit Page Configuration
│   ├── Title: "💰 Expense Tracking System"
│   ├── Icon: 💰
│   └── Layout: Wide
│
└── Two Tabs
    │
    ├── Tab 1: Add/Update Expenses
    │   │
    │   └── dd_update.render_add_update_form()
    │       │
    │       ├── Date Input
    │       ├── Form (5 entries)
    │       │   ├── Amount Input (5x)
    │       │   ├── Category Select (5x)
    │       │   └── Notes Input (5x)
    │       └── Submit Button
    │
    └── Tab 2: Analytics Dashboard
        │
        └── analytics_tab.render_analytics()
            │
            ├── Date Range Selection
            │   ├── Start Date
            │   └── End Date
            │
            ├── Metrics Cards (3-column)
            │   ├── Total Spent
            │   ├── Avg per Category
            │   └── Highest Category
            │
            ├── Visualizations (2-column grid)
            │   ├── Pie Chart | Donut Chart
            │   ├── Vertical Bar | Horizontal Bar
            │   ├── Scatter Plot | Percentage Bar
            │   └── Data Table (full width)
            │
            └── Summary Statistics (4-column)
                ├── Total Categories
                ├── Highest Expense
                ├── Lowest Expense
                └── Date Range
```

---

## 💾 Data Processing Pipeline

```
Step 1: User Input
        └─ Streamlit Form State

Step 2: Validation
        └─ Date range check
        └─ Amount > 0 check

Step 3: API Call
        └─ requests.post/get()

Step 4: Response Processing
        └─ Error handling
        └─ Status code check

Step 5: Data Transformation
        └─ JSON → Python dict
        └─ Dict → Pandas DataFrame

Step 6: Calculation
        └─ Aggregations (sum, mean, max)
        └─ Percentage calculations

Step 7: Visualization
        └─ Plotly charts creation
        └─ Streamlit rendering

Step 8: Display
        └─ Charts rendered
        └─ Metrics displayed
        └─ Table shown
```

---

## 🔍 Error Handling Strategy

### Layer 1: Input Validation
```python
if start_date > end_date:
    st.error("❌ Start date cannot be after end date!")
    return
```

### Layer 2: API Call Protection
```python
try:
    response = requests.post(...)
except ConnectionError:
    return {}, "❌ Backend server not running..."
except Timeout:
    return {}, "⏱️ Request timeout..."
```

### Layer 3: Response Validation
```python
if response.status_code == 200:
    return response.json(), None
else:
    return {}, f"Failed (Status: {response.status_code})"
```

### Layer 4: Data Processing
```python
if not analytics_data:
    st.warning("⚠️ No expense data found...")
    return
```

---

## 📈 Performance Optimizations

### Caching
```python
@st.cache_data(show_spinner=False)
def fetch_expenses_with_error_handling(date_str):
    # Caches results per date_str
```

### Timeout Protection
```python
REQUEST_TIMEOUT = 5  # seconds
response = requests.get(..., timeout=REQUEST_TIMEOUT)
```

### Lazy Visualization
```python
# Charts only created when data available
# Prevents unnecessary rendering
```

---

## 🧪 Testing Approach

### Unit Test Areas
1. **API Integration**
   - Fetch expenses for date
   - Submit expenses
   - Fetch analytics

2. **Data Processing**
   - DataFrame creation
   - Metric calculations
   - Error handling

3. **UI Components**
   - Form rendering
   - Chart creation
   - Metrics display

### Integration Test Areas
1. **End-to-End Flow**
   - Tab 1: Add → Submit → Verify
   - Tab 2: Select date → View analytics
   - Error scenarios

2. **API Integration**
   - Success path
   - Error scenarios
   - Timeout handling

---

## 📦 Dependencies Tree

```
streamlit (1.58.0)
├── Used in: app.py, dd_update.py, analytics_tab.py
├── Purpose: UI framework

plotly (6.7.0)
├── Used in: analytics_tab.py
├── Modules: plotly.express, plotly.graph_objects
├── Purpose: Interactive visualizations

pandas (2.3.3)
├── Used in: analytics_tab.py
├── Purpose: Data processing (DataFrame)

requests (2.32.5)
├── Used in: dd_update.py, analytics_tab.py
├── Purpose: HTTP API calls
├── Sub-modules: requests.exceptions
```

---

## 🚀 Deployment Checklist

- ✅ Code refactored into modules
- ✅ All dependencies installed
- ✅ Error handling implemented
- ✅ Documentation complete
- ✅ Syntax validated (py_compile)
- ✅ Import structure verified
- ✅ API endpoints integrated
- ✅ Visualizations functional
- ⏳ Backend API running (separate)
- ⏳ Database configured (separate)

---

## 📝 Code Quality Metrics

| Metric | Value |
|--------|-------|
| Total Lines | ~450 |
| Files | 3 core |
| Functions | 9 |
| Modules | 3 |
| Documentation | 5 files |
| Error Handlers | 5+ |
| Visualizations | 6+ |

---

*Architecture finalized and documented. Ready for deployment!*
