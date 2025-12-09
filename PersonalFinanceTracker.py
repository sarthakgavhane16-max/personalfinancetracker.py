import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
from datetime import datetime

# Page Config
st.set_page_config(page_title="Personal Finance Tracker", page_icon="💰")

st.title("💰 Personal Finance Tracker")

DATA_FILE = "data.csv"

# Load or create data file
if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=["Date", "Type", "Category", "Amount", "Note"])
    df.to_csv(DATA_FILE, index=False)

# Sidebar
st.sidebar.header("Add Transaction")

date = st.sidebar.date_input("Date", datetime.today())
txn_type = st.sidebar.selectbox("Type", ["Income", "Expense"])

category = st.sidebar.selectbox(
    "Category",
    ["Food", "Transport", "Rent", "Bills", "Entertainment", "Shopping", "Other"]
)

amount = st.sidebar.number_input("Amount (₹)", min_value=0.0)
note = st.sidebar.text_input("Note")

if st.sidebar.button("Add Transaction"):
    new_data = pd.DataFrame([[date, txn_type, category, amount, note]],
                            columns=["Date", "Type", "Category", "Amount", "Note"])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
    st.sidebar.success("Transaction Added!")

# Filters
st.subheader("📄 Transaction History")

filter_type = st.selectbox("Filter by Type", ["All", "Income", "Expense"])

if filter_type == "All":
    filtered_df = df
else:
    filtered_df = df[df["Type"] == filter_type]

st.dataframe(filtered_df)

# Calculations
total_income = df[df["Type"] == "Income"]["Amount"].sum()
total_expense = df[df["Type"] == "Expense"]["Amount"].sum()
balance = total_income - total_expense

st.subheader("📊 Summary")
st.write(f"✅ Total Income: ₹{total_income:,.2f}")
st.write(f"❌ Total Expenses: ₹{total_expense:,.2f}")
st.write(f"💰 Current Balance: ₹{balance:,.2f}")

# Charts
st.subheader("📈 Spending Analysis")

if not df.empty:
    expense_df = df[df["Type"] == "Expense"]

    if not expense_df.empty:
        category_data = expense_df.groupby("Category")["Amount"].sum()

        fig, ax = plt.subplots()
        ax.pie(category_data, labels=category_data.index, autopct='%1.1f%%')
        ax.set_title("Expenses by Category")

        st.pyplot(fig)
