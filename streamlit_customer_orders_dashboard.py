import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Customer, Orders & Returns Dashboard",
    layout="wide"
)

@st.cache_data
def load_data():
    customers = pd.read_csv("customers.csv").drop_duplicates(subset=["Customer ID"])
    orders = pd.read_csv("orders.csv")
    returns = pd.read_csv("returns.csv")

    df = orders.merge(customers, on="Customer ID", how="left")
    df = df.merge(returns, on="Order ID", how="left")
    df["Returned_Flag"] = df["Returned"].eq("Yes").astype(int)
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%y", errors="coerce")
    df = df.dropna(subset=["Order Date"]).copy()
    return df

df = load_data()

st.title("Customer, Orders & Returns Dashboard")
st.caption("Interactive Streamlit app with Plotly charts and sidebar filters.")

# Sidebar filters
st.sidebar.header("Filters")

region_options = ["All"] + sorted(df["Region"].dropna().unique().tolist())
category_options = ["All"] + sorted(df["Category"].dropna().unique().tolist())

selected_region = st.sidebar.selectbox("Region", region_options, index=0)
selected_category = st.sidebar.selectbox("Category", category_options, index=0)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date, end_date = min_date, max_date

filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

filtered_df = filtered_df[
    (filtered_df["Order Date"].dt.date >= start_date) &
    (filtered_df["Order Date"].dt.date <= end_date)
]

# KPIs
total_orders = len(filtered_df)
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
return_rate = filtered_df["Returned_Flag"].mean() if total_orders else 0

k1, k2, k3, k4 = st.columns(4)
k1.metric("Orders", f"{total_orders:,}")
k2.metric("Total Sales", f"${total_sales:,.0f}")
k3.metric("Total Profit", f"${total_profit:,.0f}")
k4.metric("Return Rate", f"{return_rate:.1%}")

if filtered_df.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# Monthly sales over time
monthly_sales = (
    filtered_df
    .groupby(filtered_df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)
monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

fig_line = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Over Time"
)
fig_line.update_layout(xaxis_title="Month", yaxis_title="Sales")

# Profit by category box plot
fig_box = px.box(
    filtered_df,
    x="Category",
    y="Profit",
    points="outliers",
    title="Profit Distribution by Category"
)
fig_box.update_layout(xaxis_title="Category", yaxis_title="Profit")

# Sales by region bar chart
region_sales = (
    filtered_df.groupby("Region", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig_bar = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    title="Total Sales by Region"
)
fig_bar.update_layout(xaxis_title="Region", yaxis_title="Sales")

# Returns by month
returns_by_month = (
    filtered_df
    .groupby(filtered_df["Order Date"].dt.to_period("M"))["Returned_Flag"]
    .mean()
    .reset_index()
)
returns_by_month["Order Date"] = returns_by_month["Order Date"].astype(str)
returns_by_month["Return Rate"] = returns_by_month["Returned_Flag"] * 100

fig_returns = px.line(
    returns_by_month,
    x="Order Date",
    y="Return Rate",
    markers=True,
    title="Monthly Return Rate (%)"
)
fig_returns.update_layout(xaxis_title="Month", yaxis_title="Return Rate (%)")

# Layout
st.plotly_chart(fig_line, use_container_width=True)

c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(fig_box, use_container_width=True)
with c2:
    st.plotly_chart(fig_bar, use_container_width=True)

st.plotly_chart(fig_returns, use_container_width=True)

with st.expander("Preview filtered data"):
    st.dataframe(filtered_df, use_container_width=True)

st.markdown(
    """
    ### How to run locally
    Save `customers.csv`, `orders.csv`, `returns.csv`, and this script in the same folder, then run:

    ```bash
    streamlit run streamlit_customer_orders_dashboard.py
    ```
    """
)
