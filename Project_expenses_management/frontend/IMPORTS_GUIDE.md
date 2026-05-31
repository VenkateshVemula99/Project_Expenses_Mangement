# Import Structure & Dependencies

## Module Dependencies Graph

```
app.py (Main Entry Point)
├── imports: streamlit
├── imports: dd_update
│   ├── streamlit
│   ├── requests
│   ├── requests.exceptions (ConnectionError, Timeout)
│   └── datetime
│
└── imports: analytics_tab
    ├── streamlit
    ├── requests
    ├── pandas
    ├── plotly.express
    ├── plotly.graph_objects
    ├── datetime
    ├── timedelta
    └── requests.exceptions
```

## Import Breakdown

### **app.py**
```python
import streamlit as st          # UI Framework
import dd_update                # Data update module
import analytics_tab            # Analytics module
```

### **dd_update.py**
```python
import streamlit as st                           # UI Framework
import requests                                  # HTTP requests
from requests.exceptions import ConnectionError, Timeout  # Error handling
from datetime import datetime                    # Date/time handling
```

### **analytics_tab.py**
```python
import streamlit as st                           # UI Framework
import requests                                  # HTTP requests
import pandas as pd                              # Data processing
import plotly.express as px                      # Visualization (high-level)
import plotly.graph_objects as go                # Visualization (low-level)
from datetime import datetime, timedelta         # Date/time handling
from requests.exceptions import ConnectionError, Timeout  # Error handling
```

## External Dependencies

### Required Packages:
| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.58.0 | Web UI Framework |
| plotly | 6.7.0 | Interactive Charts |
| pandas | 2.3.3 | Data Processing |
| requests | 2.32.5 | HTTP Requests |

### Installation Command:
```bash
pip install streamlit==1.58.0 plotly==6.7.0 pandas==2.3.3 requests==2.32.5
```

## API Integration Points

### dd_update.py API Calls:
1. `GET {API_URL}/expenses/{date_str}` - Fetch existing expenses
2. `POST {API_URL}/expenses/{selected_date}` - Submit/update expenses

### analytics_tab.py API Calls:
1. `POST {API_URL}/analytics/` - Fetch analytics data

## Environment Configuration

### API Configuration (both modules):
```python
API_URL = "http://127.0.0.1:8000"          # Backend API base URL
REQUEST_TIMEOUT = 5                         # API request timeout (seconds)
```

### Streamlit Configuration (app.py):
```python
st.set_page_config(
    page_title="Expense Tracking System",   # Browser tab title
    page_icon="💰",                         # Browser tab icon
    layout="wide",                          # Wide layout
    initial_sidebar_state="expanded"        # Sidebar expansion
)
```

## Data Models

### Expense Object (from API):
```python
{
    "expense_date": "2024-08-01",  # Date
    "amount": 500.00,              # Amount spent
    "category": "food",            # Category
    "notes": "lunch"               # Notes
}
```

### Analytics Response (from API):
```python
{
    "rent": {
        "total": 10000,            # Total amount
        "percentage": 45.5         # Percentage of total
    },
    "food": {
        "total": 5000,
        "percentage": 22.7
    },
    # ... more categories
}
```

## Error Handling

### Common Errors:
| Error | Module | Handler |
|-------|--------|---------|
| Backend not running | Both | ConnectionError catch |
| Request timeout | Both | Timeout catch |
| Invalid status code | Both | Status code check |
| Data parsing error | Both | Exception catch |

### User-Facing Messages:
- ❌ Backend server not running
- ⏱️ Request timeout
- Error: {error_message}
- ✅ Success notifications

## Function Call Hierarchy

```
app.py
├── dd_update.render_add_update_form()
│   ├── dd_update.fetch_expenses_with_error_handling()
│   │   └── requests.get() [API Call]
│   └── dd_update.submit_expenses()
│       └── requests.post() [API Call]
│
└── analytics_tab.render_analytics()
    ├── analytics_tab.fetch_analytics_data()
    │   └── requests.post() [API Call]
    └── analytics_tab.process_analytics_data()
        ├── pandas.DataFrame()
        ├── plotly.express charts
        └── plotly.graph_objects charts
```

## File Size & Complexity

| File | Lines | Functions | Complexity |
|------|-------|-----------|-----------|
| app.py | ~46 | 0 | Low (Configuration only) |
| dd_update.py | ~108 | 3 | Medium (Form handling) |
| analytics_tab.py | ~290+ | 3 | High (6+ Visualizations) |

## Performance Considerations

### Caching:
```python
@st.cache_data(show_spinner=False)  # Cache in dd_update.py
def fetch_expenses_with_error_handling(date_str):
    ...
```

### Request Optimization:
- Timeout: 5 seconds (prevents hanging)
- Error handling: Graceful failures
- Re-runs: Minimal, only on form submission

## Version Compatibility

- Python: 3.8+
- Streamlit: 1.58.0+
- Plotly: 6.7.0+
- Pandas: 2.3.0+
- Requests: 2.32.0+

## Next Steps

1. ✅ All modules created
2. ✅ All imports verified
3. ✅ Dependencies installed
4. ⏳ Start backend API
5. ⏳ Run `streamlit run app.py`
6. ⏳ Test both tabs
