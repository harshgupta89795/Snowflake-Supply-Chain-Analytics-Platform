import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

st.set_page_config(page_title="FreshWave Executive Dashboard", page_icon="📦", layout="wide")

st.title("📦 FreshWave Supply Chain Analytics")
st.subheader("Executive Supply Chain Dashboard")
st.markdown("---")

session = get_active_session()

st.sidebar.title("🔐 Role Simulation")
selected_role = st.sidebar.selectbox(
    "Select Role",
    ["ACCOUNTADMIN","FW_ADMIN","SUPPLY_CHAIN_MANAGER","DEMAND_PLANNER","WAREHOUSE_OPS","DATA_VIEWER"]
)
st.sidebar.success(f"Current Role: {selected_role}")

query = '''
SELECT *
FROM REPORTING.EXECUTIVE_SUPPLY_CHAIN_DASHBOARD
ORDER BY WEEK;
'''

df = session.sql(query).to_pandas()

def human_currency(v):
    if pd.isna(v):
        return "$0.00"
    if v >= 1_000_000:
        return f"${v/1_000_000:.2f}M"
    if v >= 1_000:
        return f"${v/1_000:.2f}K"
    return f"${v:.2f}"

total_shipments = df["TOTAL_SHIPMENTS"].sum()
units_shipped = df["UNITS_SHIPPED"].sum()
shipping_cost = df["TOTAL_SHIPPING_COST"].fillna(0).sum()
avg_transit = df["AVG_TRANSIT_DAYS"].mean()
on_time = df["ON_TIME_DELIVERY_PERCENT"].mean()

st.markdown("## Executive KPIs")
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("🚚 Total Shipments", f"{total_shipments:,.0f}")
c2.metric("📦 Units Shipped", f"{units_shipped:,.0f}")
if selected_role in ["ACCOUNTADMIN","FW_ADMIN","SUPPLY_CHAIN_MANAGER"]:
    c3.metric("💰 Shipping Cost", human_currency(shipping_cost))
else:
    c3.metric("💰 Shipping Cost","********")
c4.metric("🚛 Avg Transit Days", f"{avg_transit:.2f}")
c5.metric("✅ On-Time %", f"{on_time:.2f}%")

st.divider()

st.subheader("📈 Weekly Shipment Trend")
st.line_chart(df.set_index("WEEK")["TOTAL_SHIPMENTS"])

st.subheader("📦 Weekly Units Shipped")
st.bar_chart(df.set_index("WEEK")["UNITS_SHIPPED"])

st.subheader("💰 Weekly Shipping Cost")
if selected_role in ["ACCOUNTADMIN","FW_ADMIN","SUPPLY_CHAIN_MANAGER"]:
    st.bar_chart(df.set_index("WEEK")["TOTAL_SHIPPING_COST"])
else:
    st.warning("🚫 Shipping Cost is masked for your role.")

st.subheader("🚛 Average Transit Days")
st.line_chart(df.set_index("WEEK")["AVG_TRANSIT_DAYS"])

st.subheader("✅ On-Time Delivery Percentage")
st.line_chart(df.set_index("WEEK")["ON_TIME_DELIVERY_PERCENT"])

st.divider()
st.subheader("📋 Executive Supply Chain Summary")

display_df = df.copy()
num_cols = display_df.select_dtypes(include="number").columns
display_df[num_cols] = display_df[num_cols].round(2)

if selected_role not in ["ACCOUNTADMIN","FW_ADMIN","SUPPLY_CHAIN_MANAGER"] and "TOTAL_SHIPPING_COST" in display_df.columns:
    display_df["TOTAL_SHIPPING_COST"] = "********"

st.dataframe(display_df, use_container_width=True)

st.markdown("---")