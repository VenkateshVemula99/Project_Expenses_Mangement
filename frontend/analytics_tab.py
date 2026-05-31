"""
Analytics Tab Module - Handles expense analytics and visualizations
"""

import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from requests.exceptions import ConnectionError, Timeout

API_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 5


def fetch_analytics_data(start_date, end_date):
    """Fetch analytics data from the backend API."""
    try:
        response = requests.post(
            f"{API_URL}/analytics/",
            json={
                "start_date": str(start_date),
                "end_date": str(end_date)
            },
            timeout=REQUEST_TIMEOUT
        )
        if response.status_code == 200:
            return response.json(), None
        else:
            return {}, f"Failed to fetch analytics (Status: {response.status_code})"
    except ConnectionError:
        return {}, "❌ Backend server not running. Please ensure the API is started."
    except Timeout:
        return {}, "⏱️ Request timeout. Backend server is not responding."
    except Exception as e:
        return {}, f"Error: {str(e)}"


def process_analytics_data(data):
    """Process raw analytics data into a DataFrame."""
    if not data:
        return pd.DataFrame()

    categories = []
    amounts = []
    percentages = []

    for category, details in data.items():
        categories.append(category.capitalize())
        amounts.append(details['total'])
        percentages.append(details['percentage'])

    df = pd.DataFrame({
        'Category': categories,
        'Amount': amounts,
        'Percentage': percentages
    })

    return df


def render_analytics():
    """Render the complete analytics dashboard with multiple visualizations."""
    st.subheader("📊 Expense Analytics Dashboard")

    # Date range selector
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input(
            "Start Date",
            value=datetime.now() - timedelta(days=30),
            key="analytics_start_date"
        )
    with col2:
        end_date = st.date_input(
            "End Date",
            value=datetime.now(),
            key="analytics_end_date"
        )

    if start_date > end_date:
        st.error("❌ Start date cannot be after end date!")
        return

    # Fetch analytics data
    analytics_data, error = fetch_analytics_data(start_date, end_date)

    if error:
        st.error(error)
        return

    if not analytics_data:
        st.warning("⚠️ No expense data found for the selected date range.")
        return

    # Process data
    df = process_analytics_data(analytics_data)

    # Calculate metrics
    total_spent = df['Amount'].sum()
    avg_category = df['Amount'].mean()
    max_category = df.loc[df['Amount'].idxmax()]

    # Display metrics
    st.markdown("---")
    st.subheader("💰 Key Metrics")
    metric_col1, metric_col2, metric_col3 = st.columns(3)

    with metric_col1:
        st.metric(
            label="Total Spent",
            value=f"₹{total_spent:,.2f}",
            delta=None
        )

    with metric_col2:
        st.metric(
            label="Avg per Category",
            value=f"₹{avg_category:,.2f}",
            delta=None
        )

    with metric_col3:
        st.metric(
            label="Highest Category",
            value=max_category['Category'],
            delta=f"₹{max_category['Amount']:,.2f}"
        )

    st.markdown("---")

    # Create visualizations
    st.subheader("📈 Visualizations")

    # Row 1: Pie Chart and Donut Chart
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Expense Distribution (Pie Chart)")
        fig_pie = px.pie(
            df,
            values='Amount',
            names='Category',
            title="Expense Breakdown by Category",
            color_discrete_sequence=px.colors.qualitative.Set3,
            hole=0
        )
        fig_pie.update_traces(
            textposition='inside',
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Amount: ₹%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        st.markdown("#### Expense Distribution (Donut Chart)")
        fig_donut = px.pie(
            df,
            values='Amount',
            names='Category',
            title="Expense Breakdown by Category",
            color_discrete_sequence=px.colors.qualitative.Pastel,
            hole=0.4
        )
        fig_donut.update_traces(
            textposition='inside',
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Amount: ₹%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
        )
        st.plotly_chart(fig_donut, use_container_width=True)

    # Row 2: Bar Chart and Horizontal Bar Chart
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Amount by Category (Bar Chart)")
        fig_bar = px.bar(
            df,
            x='Category',
            y='Amount',
            title="Expenses by Category",
            color='Amount',
            color_continuous_scale='Viridis',
            labels={'Amount': 'Amount (₹)', 'Category': 'Category'},
            text='Amount'
        )
        fig_bar.update_traces(
            texttemplate='₹%{text:,.0f}',
            textposition='auto',
            hovertemplate='<b>%{x}</b><br>Amount: ₹%{y:,.2f}<extra></extra>'
        )
        fig_bar.update_layout(showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)

    with col2:
        st.markdown("#### Amount by Category (Horizontal Bar)")
        fig_hbar = px.bar(
            df.sort_values('Amount'),
            y='Category',
            x='Amount',
            orientation='h',
            title="Expenses by Category (Sorted)",
            color='Amount',
            color_continuous_scale='Plasma',
            labels={'Amount': 'Amount (₹)', 'Category': 'Category'},
            text='Amount'
        )
        fig_hbar.update_traces(
            texttemplate='₹%{text:,.0f}',
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>Amount: ₹%{x:,.2f}<extra></extra>'
        )
        fig_hbar.update_layout(showlegend=False)
        st.plotly_chart(fig_hbar, use_container_width=True)

    # Row 3: Category Comparison and Percentage Distribution
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Category Comparison (Scatter Plot)")
        fig_scatter = px.scatter(
            df,
            x='Category',
            y='Amount',
            size='Amount',
            color='Category',
            title="Category Spending Analysis",
            hover_name='Category',
            hover_data={'Amount': ':.2f', 'Category': False},
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig_scatter.update_traces(
            hovertemplate='<b>%{hoverName}</b><br>Amount: ₹%{y:,.2f}<extra></extra>'
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    with col2:
        st.markdown("#### Percentage Distribution by Category")
        fig_perc = go.Figure(data=[
            go.Bar(
                y=df['Category'],
                x=df['Percentage'],
                orientation='h',
                text=df['Percentage'].apply(lambda x: f"{x:.1f}%"),
                textposition='auto',
                marker=dict(
                    color=df['Percentage'],
                    colorscale='Blues',
                    showscale=True
                ),
                hovertemplate='<b>%{y}</b><br>Percentage: %{x:.1f}%<extra></extra>'
            )
        ])
        fig_perc.update_layout(
            title="Percentage Distribution",
            xaxis_title="Percentage (%)",
            yaxis_title="Category",
            height=400
        )
        st.plotly_chart(fig_perc, use_container_width=True)

    # Row 4: Data Table
    st.markdown("---")
    st.subheader("📋 Detailed Breakdown")

    # Create a formatted table
    df_display = df.copy()
    df_display['Amount'] = df_display['Amount'].apply(lambda x: f"₹{x:,.2f}")
    df_display['Percentage'] = df_display['Percentage'].apply(lambda x: f"{x:.2f}%")

    st.dataframe(
        df_display,
        use_container_width=True,
        hide_index=True
    )

    # Summary statistics
    st.markdown("---")
    st.subheader("📊 Summary Statistics")

    summary_col1, summary_col2, summary_col3, summary_col4 = st.columns(4)

    with summary_col1:
        st.metric("Total Categories", len(df))

    with summary_col2:
        st.metric("Highest Expense", f"₹{df['Amount'].max():,.2f}")

    with summary_col3:
        st.metric("Lowest Expense", f"₹{df['Amount'].min():,.2f}")

    with summary_col4:
        st.metric("Date Range", f"{start_date} to {end_date}")

    st.markdown("---")
