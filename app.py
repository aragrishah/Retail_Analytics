<<<<<<< HEAD

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="StorePulse",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 0rem;
        overflow: visible;
    }

    [data-testid="stSidebar"] {
        background-color: #17365D;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    [data-testid="stMetric"] {
        background-color: #F3F7FA;
        padding: 12px;
        border-radius: 10px;
        border-left: 4px solid #20B8A5;
    }

    [data-testid="stMetricLabel"] {
        font-size: 13px;
    }

    [data-testid="stMetricValue"] {
        font-size: 24px;
    }

    h1 {
        color: #17365D;
        font-size: 28px !important;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.7rem;
    }
</style>
""", unsafe_allow_html=True)


# Load data
DATA_DIR = Path("data")

orders = pd.read_csv(
    DATA_DIR / "processed" / "orders_historical.csv",
    parse_dates=["OrderDate"]
)

customers = pd.read_csv(DATA_DIR / "raw" / "customers.csv")
products = pd.read_csv(DATA_DIR / "raw" / "products.csv")
regions = pd.read_csv(DATA_DIR / "raw" / "regions.csv")

# Merge orders with product details
data = orders.merge(
    products,
    on="ProductID",
    how="left"
)

# Merge orders with regional details
data = data.merge(
    regions[["RegionID", "Region"]],
    on="RegionID",
    how="left"
)

# Sidebar navigation
st.sidebar.title("📊 StorePulse")
st.sidebar.caption("RETAIL ANALYTICS")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Product Analysis",
        "Customer Analysis",
        "Regional Analysis",
        "Sales Forecast",
        "Anomaly Detection"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Retail Intelligence Dashboard")

# Executive Overview
if page == "Executive Overview":

    st.title("Executive Overview")
    st.caption("Business performance at a glance")

    # KPIs
    total_sales = orders["Sales"].sum()
    total_profit = orders["Profit"].sum()
    total_orders = orders["OrderID"].nunique()
    margin = total_profit / total_sales * 100

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Sales", f"₹{total_sales:,.0f}")
    c2.metric("Total Profit", f"₹{total_profit:,.0f}")
    c3.metric("Total Orders", f"{total_orders:,}")
    c4.metric("Profit Margin", f"{margin:.2f}%")

    st.divider()

    # Monthly sales
    monthly_sales = (
        orders.set_index("OrderDate")["Sales"]
        .resample("MS")
        .sum()
        .reset_index()
    )

    monthly_sales.columns = ["Month", "Sales"]

    fig_monthly = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        title="Monthly Sales Trend",
        markers=True
    )

    fig_monthly.update_traces(
        line_color="#20B8A5",
        line_width=3
    )

    fig_monthly.update_layout(
        height=320,
        margin=dict(l=15, r=15, t=45, b=15),
        template="plotly_white"
    )

    # Category sales
    category_sales = (
        data.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig_category = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Sales by Category",
        color_discrete_sequence=["#20B8A5"]
    )

    fig_category.update_layout(
        height=320,
        margin=dict(l=15, r=15, t=45, b=15),
        template="plotly_white"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig_monthly,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.plotly_chart(
            fig_category,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Product Analysis
elif page == "Product Analysis":

    st.title("Product Analysis")
    st.caption("Understand product-level profitability")

    product_performance = (
        data.groupby(["ProductName", "Category"])
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )
        .reset_index()
    )

    total_products = len(product_performance)
    profitable = (product_performance["Profit"] > 0).sum()
    loss_making = (product_performance["Profit"] < 0).sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Products", f"{total_products:,}")
    c2.metric("Profitable Products", f"{profitable:,}")
    c3.metric("Loss-Making Products", f"{loss_making:,}")

    st.divider()

    top_profit = product_performance.nlargest(10, "Profit")
    top_loss = product_performance.nsmallest(10, "Profit")

    fig_profit = px.bar(
        top_profit.sort_values("Profit"),
        x="Profit",
        y="ProductName",
        orientation="h",
        title="Top 10 Most Profitable Products",
        color_discrete_sequence=["#20B8A5"]
    )

    fig_profit.update_layout(
        height=440,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Profit"
    )

    fig_loss = px.bar(
        top_loss.sort_values("Profit", ascending=False),
        x="Profit",
        y="ProductName",
        orientation="h",
        title="Top 10 Loss-Making Products",
        color_discrete_sequence=["#E76F51"]
    )

    fig_loss.update_layout(
        height=440,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Profit"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig_profit,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.plotly_chart(
            fig_loss,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Customer Analysis

elif page == "Customer Analysis":

    st.title("Customer Analysis")
    st.caption("Understand customer value and segment performance")

    # Prepare customer data
    customer_data = orders.merge(
        customers,
        on="CustomerID",
        how="left"
    )

    customer_performance = (
        customer_data.groupby(
            ["CustomerID", "CustomerName", "Segment"]
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("OrderID", "nunique")
        )
        .reset_index()
    )

    # KPIs
    total_customers = customer_performance["CustomerID"].nunique()
    total_customer_sales = customer_performance["Sales"].sum()
    avg_customer_sales = (
        total_customer_sales / total_customers
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Customer Sales", f"₹{total_customer_sales:,.0f}")
    c3.metric("Avg. Sales per Customer", f"₹{avg_customer_sales:,.0f}")

    st.divider()

    # Top 10 Customers
    top_customers = customer_performance.nlargest(10, "Sales")

    fig_customers = px.bar(
        top_customers.sort_values("Sales"),
        x="Sales",
        y="CustomerName",
        orientation="h",
        title="Top 10 Customers by Sales",
        color_discrete_sequence=["#20B8A5"]
    )

    fig_customers.update_layout(
        height=350,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Sales"
    )

    # Sales by Customer Segment
    segment_sales = (
        customer_performance.groupby("Segment")["Sales"]
        .sum()
        .reset_index()
    )

    fig_segment = px.pie(
        segment_sales,
        names="Segment",
        values="Sales",
        hole=0.55,
        title="Sales by Customer Segment",
        color_discrete_sequence=[
            "#20B8A5", "#17365D", "#2F80ED"
        ]
    )

    fig_segment.update_layout(
        height=350,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig_customers,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.plotly_chart(
            fig_segment,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Regional Analysis


elif page == "Regional Analysis":

    st.title("Regional Analysis")
    st.caption("Compare sales and profitability across regions")

    # Regional performance
    regional_performance = (
        data.groupby("Region")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("OrderID", "nunique")
        )
        .reset_index()
    )

    # KPIs
    total_regions = regional_performance["Region"].nunique()

    highest_sales_region = regional_performance.loc[
        regional_performance["Sales"].idxmax(), "Region"
    ]

    highest_profit_region = regional_performance.loc[
        regional_performance["Profit"].idxmax(), "Region"
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Regions", total_regions)
    c2.metric("Highest Sales Region", highest_sales_region)
    c3.metric("Highest Profit Region", highest_profit_region)

    st.divider()

    # Regional charts
    col1, col2 = st.columns(2)

    with col1:
        fig_sales = px.bar(
            regional_performance.sort_values("Sales"),
            x="Sales",
            y="Region",
            orientation="h",
            title="Sales by Region",
            text_auto=".2s",
            color_discrete_sequence=["#20B8A5"]
        )

        fig_sales.update_layout(
            height=350,
            template="plotly_white",
            margin=dict(l=10, r=10, t=45, b=10),
            xaxis_title="Sales",
            yaxis_title=""
        )

        st.plotly_chart(
            fig_sales,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        fig_profit = px.bar(
            regional_performance.sort_values("Profit"),
            x="Profit",
            y="Region",
            orientation="h",
            title="Profit by Region",
            text_auto=".2s",
            color_discrete_sequence=["#2F80ED"]
        )

        fig_profit.update_layout(
            height=350,
            template="plotly_white",
            margin=dict(l=10, r=10, t=45, b=10),
            xaxis_title="Profit",
            yaxis_title=""
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Sales Forecast

elif page == "Sales Forecast":

    st.title("Sales Forecast")
    st.caption("Historical sales performance and future predictions")

    forecast_df = pd.read_csv(
        DATA_DIR / "exports" / "sales_forecast.csv",
        parse_dates=["Month"]
    )

    monthly_sales = (
        orders.set_index("OrderDate")["Sales"]
        .resample("MS")
        .sum()
        .reset_index()
    )

    monthly_sales.columns = ["Month", "Sales"]

    next_month_sales = forecast_df["Forecasted Sales"].iloc[0]
    average_forecast = forecast_df["Forecasted Sales"].mean()

    c1, c2 = st.columns(2)

    c1.metric(
        "Next Month Forecast",
        f"₹{next_month_sales:,.0f}"
    )

    c2.metric(
        "Average Monthly Forecast",
        f"₹{average_forecast:,.0f}"
    )

    st.divider()

    fig = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        title="Historical vs Forecasted Sales",
        markers=True
    )

    fig.add_scatter(
        x=forecast_df["Month"],
        y=forecast_df["Forecasted Sales"],
        mode="lines+markers",
        name="Forecast",
        line=dict(color="#E76F51", dash="dash", width=3)
    )

    fig.update_traces(
        line=dict(color="#20B8A5", width=3),
        selector=dict(name="Sales")
    )

    fig.update_layout(
        height=350,
        template="plotly_white",
        margin=dict(l=10, r=10, t=45, b=10),
        xaxis_title="Month",
        yaxis_title="Sales"
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.subheader("Forecast Details")

        st.dataframe(
            forecast_df.round(2),
            hide_index=True,
            use_container_width=True,
            height=150
        )



# Anomaly Detection

elif page == "Anomaly Detection":

    st.title("Anomaly Detection")
    st.caption("Identify unusual transactions using Isolation Forest")

    anomalies = pd.read_csv(
        DATA_DIR / "exports" / "anomalous_transactions.csv"
    )

    total_transactions = len(orders)
    anomaly_count = len(anomalies)
    normal_count = total_transactions - anomaly_count
    anomaly_rate = anomaly_count / total_transactions * 100

    # KPIs
    c1, c2, c3 = st.columns(3)

    c1.metric("Total Transactions", f"{total_transactions:,}")
    c2.metric("Anomalies Detected", f"{anomaly_count:,}")
    c3.metric("Anomaly Rate", f"{anomaly_rate:.2f}%")

    st.divider()

    # Transaction distribution
    distribution = pd.DataFrame({
        "Status": ["Normal", "Anomaly"],
        "Transactions": [normal_count, anomaly_count]
    })

    fig = px.bar(
        distribution,
        x="Status",
        y="Transactions",
        title="Normal vs Anomalous Transactions",
        color="Status",
        color_discrete_map={
            "Normal": "#20B8A5",
            "Anomaly": "#E76F51"
        },
        text_auto=True
    )

    fig.update_layout(
        height=350,
        template="plotly_white",
        showlegend=False,
        margin=dict(l=10, r=10, t=45, b=10)
    )

    # Side-by-side layout
    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.subheader("Flagged Transactions")

        display_columns = [
            col for col in [
                "OrderID",
                "Sales",
                "Profit",
                "Discount",
                "Quantity"
            ]
            if col in anomalies.columns
        ]

        st.dataframe(
            anomalies[display_columns].round(2).head(8),
            hide_index=True,
            use_container_width=True,
            height=300
        )

        st.download_button(
            label="Download All Anomalies",
            data=anomalies.to_csv(index=False),
            file_name="StorePulse_Anomalies.csv",
            mime="text/csv"
=======

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="StorePulse",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 0rem;
        overflow: visible;
    }

    [data-testid="stSidebar"] {
        background-color: #17365D;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    [data-testid="stMetric"] {
        background-color: #F3F7FA;
        padding: 12px;
        border-radius: 10px;
        border-left: 4px solid #20B8A5;
    }

    [data-testid="stMetricLabel"] {
        font-size: 13px;
    }

    [data-testid="stMetricValue"] {
        font-size: 24px;
    }

    h1 {
        color: #17365D;
        font-size: 28px !important;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.7rem;
    }
</style>
""", unsafe_allow_html=True)


# Load data
DATA_DIR = Path("data")

orders = pd.read_csv(
    DATA_DIR / "processed" / "orders_historical.csv",
    parse_dates=["OrderDate"]
)

customers = pd.read_csv(DATA_DIR / "raw" / "customers.csv")
products = pd.read_csv(DATA_DIR / "raw" / "products.csv")
regions = pd.read_csv(DATA_DIR / "raw" / "regions.csv")

# Merge orders with product details
data = orders.merge(
    products,
    on="ProductID",
    how="left"
)

# Merge orders with regional details
data = data.merge(
    regions[["RegionID", "Region"]],
    on="RegionID",
    how="left"
)

# Sidebar navigation
st.sidebar.title("📊 StorePulse")
st.sidebar.caption("RETAIL ANALYTICS")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Product Analysis",
        "Customer Analysis",
        "Regional Analysis",
        "Sales Forecast",
        "Anomaly Detection"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Retail Intelligence Dashboard")

# Executive Overview
if page == "Executive Overview":

    st.title("Executive Overview")
    st.caption("Business performance at a glance")

    # KPIs
    total_sales = orders["Sales"].sum()
    total_profit = orders["Profit"].sum()
    total_orders = orders["OrderID"].nunique()
    margin = total_profit / total_sales * 100

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Sales", f"₹{total_sales:,.0f}")
    c2.metric("Total Profit", f"₹{total_profit:,.0f}")
    c3.metric("Total Orders", f"{total_orders:,}")
    c4.metric("Profit Margin", f"{margin:.2f}%")

    st.divider()

    # Monthly sales
    monthly_sales = (
        orders.set_index("OrderDate")["Sales"]
        .resample("MS")
        .sum()
        .reset_index()
    )

    monthly_sales.columns = ["Month", "Sales"]

    fig_monthly = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        title="Monthly Sales Trend",
        markers=True
    )

    fig_monthly.update_traces(
        line_color="#20B8A5",
        line_width=3
    )

    fig_monthly.update_layout(
        height=320,
        margin=dict(l=15, r=15, t=45, b=15),
        template="plotly_white"
    )

    # Category sales
    category_sales = (
        data.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig_category = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        title="Sales by Category",
        color_discrete_sequence=["#20B8A5"]
    )

    fig_category.update_layout(
        height=320,
        margin=dict(l=15, r=15, t=45, b=15),
        template="plotly_white"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig_monthly,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.plotly_chart(
            fig_category,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Product Analysis
elif page == "Product Analysis":

    st.title("Product Analysis")
    st.caption("Understand product-level profitability")

    product_performance = (
        data.groupby(["ProductName", "Category"])
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )
        .reset_index()
    )

    total_products = len(product_performance)
    profitable = (product_performance["Profit"] > 0).sum()
    loss_making = (product_performance["Profit"] < 0).sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Products", f"{total_products:,}")
    c2.metric("Profitable Products", f"{profitable:,}")
    c3.metric("Loss-Making Products", f"{loss_making:,}")

    st.divider()

    top_profit = product_performance.nlargest(10, "Profit")
    top_loss = product_performance.nsmallest(10, "Profit")

    fig_profit = px.bar(
        top_profit.sort_values("Profit"),
        x="Profit",
        y="ProductName",
        orientation="h",
        title="Top 10 Most Profitable Products",
        color_discrete_sequence=["#20B8A5"]
    )

    fig_profit.update_layout(
        height=440,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Profit"
    )

    fig_loss = px.bar(
        top_loss.sort_values("Profit", ascending=False),
        x="Profit",
        y="ProductName",
        orientation="h",
        title="Top 10 Loss-Making Products",
        color_discrete_sequence=["#E76F51"]
    )

    fig_loss.update_layout(
        height=440,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Profit"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig_profit,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.plotly_chart(
            fig_loss,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Customer Analysis

elif page == "Customer Analysis":

    st.title("Customer Analysis")
    st.caption("Understand customer value and segment performance")

    # Prepare customer data
    customer_data = orders.merge(
        customers,
        on="CustomerID",
        how="left"
    )

    customer_performance = (
        customer_data.groupby(
            ["CustomerID", "CustomerName", "Segment"]
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("OrderID", "nunique")
        )
        .reset_index()
    )

    # KPIs
    total_customers = customer_performance["CustomerID"].nunique()
    total_customer_sales = customer_performance["Sales"].sum()
    avg_customer_sales = (
        total_customer_sales / total_customers
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Customer Sales", f"₹{total_customer_sales:,.0f}")
    c3.metric("Avg. Sales per Customer", f"₹{avg_customer_sales:,.0f}")

    st.divider()

    # Top 10 Customers
    top_customers = customer_performance.nlargest(10, "Sales")

    fig_customers = px.bar(
        top_customers.sort_values("Sales"),
        x="Sales",
        y="CustomerName",
        orientation="h",
        title="Top 10 Customers by Sales",
        color_discrete_sequence=["#20B8A5"]
    )

    fig_customers.update_layout(
        height=350,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Sales"
    )

    # Sales by Customer Segment
    segment_sales = (
        customer_performance.groupby("Segment")["Sales"]
        .sum()
        .reset_index()
    )

    fig_segment = px.pie(
        segment_sales,
        names="Segment",
        values="Sales",
        hole=0.55,
        title="Sales by Customer Segment",
        color_discrete_sequence=[
            "#20B8A5", "#17365D", "#2F80ED"
        ]
    )

    fig_segment.update_layout(
        height=350,
        margin=dict(l=10, r=10, t=45, b=10),
        template="plotly_white"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            fig_customers,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.plotly_chart(
            fig_segment,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Regional Analysis


elif page == "Regional Analysis":

    st.title("Regional Analysis")
    st.caption("Compare sales and profitability across regions")

    # Regional performance
    regional_performance = (
        data.groupby("Region")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("OrderID", "nunique")
        )
        .reset_index()
    )

    # KPIs
    total_regions = regional_performance["Region"].nunique()

    highest_sales_region = regional_performance.loc[
        regional_performance["Sales"].idxmax(), "Region"
    ]

    highest_profit_region = regional_performance.loc[
        regional_performance["Profit"].idxmax(), "Region"
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Regions", total_regions)
    c2.metric("Highest Sales Region", highest_sales_region)
    c3.metric("Highest Profit Region", highest_profit_region)

    st.divider()

    # Regional charts
    col1, col2 = st.columns(2)

    with col1:
        fig_sales = px.bar(
            regional_performance.sort_values("Sales"),
            x="Sales",
            y="Region",
            orientation="h",
            title="Sales by Region",
            text_auto=".2s",
            color_discrete_sequence=["#20B8A5"]
        )

        fig_sales.update_layout(
            height=350,
            template="plotly_white",
            margin=dict(l=10, r=10, t=45, b=10),
            xaxis_title="Sales",
            yaxis_title=""
        )

        st.plotly_chart(
            fig_sales,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        fig_profit = px.bar(
            regional_performance.sort_values("Profit"),
            x="Profit",
            y="Region",
            orientation="h",
            title="Profit by Region",
            text_auto=".2s",
            color_discrete_sequence=["#2F80ED"]
        )

        fig_profit.update_layout(
            height=350,
            template="plotly_white",
            margin=dict(l=10, r=10, t=45, b=10),
            xaxis_title="Profit",
            yaxis_title=""
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True,
            config={"displayModeBar": False}
        )

# Sales Forecast

elif page == "Sales Forecast":

    st.title("Sales Forecast")
    st.caption("Historical sales performance and future predictions")

    forecast_df = pd.read_csv(
        DATA_DIR / "exports" / "sales_forecast.csv",
        parse_dates=["Month"]
    )

    monthly_sales = (
        orders.set_index("OrderDate")["Sales"]
        .resample("MS")
        .sum()
        .reset_index()
    )

    monthly_sales.columns = ["Month", "Sales"]

    next_month_sales = forecast_df["Forecasted Sales"].iloc[0]
    average_forecast = forecast_df["Forecasted Sales"].mean()

    c1, c2 = st.columns(2)

    c1.metric(
        "Next Month Forecast",
        f"₹{next_month_sales:,.0f}"
    )

    c2.metric(
        "Average Monthly Forecast",
        f"₹{average_forecast:,.0f}"
    )

    st.divider()

    fig = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        title="Historical vs Forecasted Sales",
        markers=True
    )

    fig.add_scatter(
        x=forecast_df["Month"],
        y=forecast_df["Forecasted Sales"],
        mode="lines+markers",
        name="Forecast",
        line=dict(color="#E76F51", dash="dash", width=3)
    )

    fig.update_traces(
        line=dict(color="#20B8A5", width=3),
        selector=dict(name="Sales")
    )

    fig.update_layout(
        height=350,
        template="plotly_white",
        margin=dict(l=10, r=10, t=45, b=10),
        xaxis_title="Month",
        yaxis_title="Sales"
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.subheader("Forecast Details")

        st.dataframe(
            forecast_df.round(2),
            hide_index=True,
            use_container_width=True,
            height=150
        )



# Anomaly Detection

elif page == "Anomaly Detection":

    st.title("Anomaly Detection")
    st.caption("Identify unusual transactions using Isolation Forest")

    anomalies = pd.read_csv(
        DATA_DIR / "exports" / "anomalous_transactions.csv"
    )

    total_transactions = len(orders)
    anomaly_count = len(anomalies)
    normal_count = total_transactions - anomaly_count
    anomaly_rate = anomaly_count / total_transactions * 100

    # KPIs
    c1, c2, c3 = st.columns(3)

    c1.metric("Total Transactions", f"{total_transactions:,}")
    c2.metric("Anomalies Detected", f"{anomaly_count:,}")
    c3.metric("Anomaly Rate", f"{anomaly_rate:.2f}%")

    st.divider()

    # Transaction distribution
    distribution = pd.DataFrame({
        "Status": ["Normal", "Anomaly"],
        "Transactions": [normal_count, anomaly_count]
    })

    fig = px.bar(
        distribution,
        x="Status",
        y="Transactions",
        title="Normal vs Anomalous Transactions",
        color="Status",
        color_discrete_map={
            "Normal": "#20B8A5",
            "Anomaly": "#E76F51"
        },
        text_auto=True
    )

    fig.update_layout(
        height=350,
        template="plotly_white",
        showlegend=False,
        margin=dict(l=10, r=10, t=45, b=10)
    )

    # Side-by-side layout
    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with col2:
        st.subheader("Flagged Transactions")

        display_columns = [
            col for col in [
                "OrderID",
                "Sales",
                "Profit",
                "Discount",
                "Quantity"
            ]
            if col in anomalies.columns
        ]

        st.dataframe(
            anomalies[display_columns].round(2).head(8),
            hide_index=True,
            use_container_width=True,
            height=300
        )

        st.download_button(
            label="Download All Anomalies",
            data=anomalies.to_csv(index=False),
            file_name="StorePulse_Anomalies.csv",
            mime="text/csv"
>>>>>>> 66ee5da944642a1447494de2b63454e6d1d60828
        )