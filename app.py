import streamlit as st
import pandas as pd
import plotly.express as px
from budget_planner_sqlite import BudgetPlannerSQLite

# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="MONETRA PRO",
    page_icon="📊",
    layout="wide"
)

app = BudgetPlannerSQLite()
data = app.get_transactions()

st.title("📊 MONETRA PRO Dashboard")

if not data:
    st.warning("No data yet")
    st.stop()

# =========================
# DEBUG RAW DATA
# =========================
st.write("RAW DATA:", data[:1] if data else "EMPTY")

# =========================
# CONVERT TO DATAFRAME
# =========================
df = pd.DataFrame([dict(r) for r in data])

df["month"] = df["date"].str[:7]

st.write("COLUMNS:", df.columns)

# =========================
# SAFETY CHECK
# =========================
if df.empty:
    st.warning("No data available")
    st.stop()

if "amount" not in df.columns:
    st.error(f"Missing 'amount'. Columns found: {list(df.columns)}")
    st.stop()

# =========================
# SIDEBAR INPUT
# =========================
st.sidebar.header("➕ Add Transaction")

with st.sidebar.form("form"):
    ttype = st.selectbox("Type", ["income", "expense"])
    desc = st.text_input("Description")
    amount = st.number_input("Amount", min_value=0.0, step=1000.0)

    cat = st.selectbox("Category", [
        "Food", "Transport", "Lifestyle",
        "Bills", "Shopping", "Health",
        "Entertainment", "Education",
        "Salary", "Other"
    ])

    submit = st.form_submit_button("Add")

    if submit:
        app.add_transaction(ttype, desc, amount, cat)
        st.rerun()

# =========================
# KPI
# =========================
income = df[df["type"] == "income"]["amount"].sum()
expense = df[df["type"] == "expense"]["amount"].sum()
balance = income - expense

c1, c2, c3 = st.columns(3)
c1.metric("💰 Income", f"Rp {income:,.0f}")
c2.metric("💸 Expense", f"Rp {expense:,.0f}")
c3.metric("🏦 Balance", f"Rp {balance:,.0f}")

st.divider()

# =========================
# CASHFLOW TREND (LINE)
# =========================
st.subheader("📈 Cashflow Trend")

monthly = df.groupby(["month", "type"])["amount"].sum().reset_index()

fig = px.line(
    monthly,
    x="month",
    y="amount",
    color="type",
    markers=True,
    title="Income vs Expense Trend"
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# EXPENSE PIE (PRO)
# =========================
st.subheader("🥧 Expense Breakdown")

expense_df = df[df["type"] == "expense"]

if expense_df.empty:
    st.info("No expense data")
    st.stop()

if len(expense_df) > 0:
    pie = expense_df.groupby("category")["amount"].sum().reset_index()

    fig2 = px.pie(
        pie,
        names="category",
        values="amount",
        hole=0.45,
        title="Expense Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info("No expense data")

# =========================
# CATEGORY BAR (COLORED)
# =========================
st.subheader("📊 Expense by Category")

bar = expense_df.groupby("category")["amount"].sum().reset_index()

fig3 = px.bar(
    bar,
    x="category",
    y="amount",
    color="category",
    text_auto=True,
    title="Category Spending"
)

st.plotly_chart(fig3, use_container_width=True)

# =========================
# TREND PER CATEGORY
# =========================
st.subheader("📉 Category Trend")

trend = expense_df.groupby(["month", "category"])["amount"].sum().reset_index()

fig4 = px.line(
    trend,
    x="month",
    y="amount",
    color="category",
    markers=True,
    title="Spending Trend per Category"
)

st.plotly_chart(fig4, use_container_width=True)

# =========================
# TABLE
# =========================
st.subheader("📄 Transactions")

st.dataframe(df.sort_values("date", ascending=False), use_container_width=True)