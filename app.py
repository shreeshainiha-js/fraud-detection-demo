import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------
# Sample Data
# -------------------
data = {
    "transaction_id": range(1, 11),
    "account_id": [101,102,103,101,102,103,101,102,103,101],
    "amount": [5000, 200000, 3000, 6000, 1000000, 4500, 7000, 8000, 400000, 500]
}
df = pd.DataFrame(data)

# -------------------
# Fraud Detection Rule
# -------------------
df['suspicious'] = (
    (df['amount'] > 100000) |
    (df['amount'] > 3 * df.groupby('account_id')['amount'].transform('mean'))
)

# -------------------
# Streamlit App
# -------------------
st.set_page_config(page_title="Fraud Detection Dashboard", layout="wide")

# Title & Description
st.title("💰 Fraud Detection Dashboard")
st.subheader("Detecting Suspicious Transactions in Real Time")
st.markdown("""
This dashboard flags transactions that may indicate money laundering or fraud.
Use the filters in the sidebar to explore the data.
""")

# -------------------
# Sidebar Filters
# -------------------
st.sidebar.header("Filters")
accounts = df['account_id'].unique()
selected_account = st.sidebar.selectbox("Select Account ID:", accounts)
threshold = st.sidebar.slider("Suspicious Amount Threshold:", min_value=0, max_value=1000000, value=100000)

# Filtered Data
filtered_df = df[
    (df['account_id'] == selected_account) &
    (df['amount'] > threshold)
]

# -------------------
# Metrics
# -------------------
col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", len(df))
col2.metric("Suspicious Transactions", len(df[df['suspicious']]))
col3.metric("Max Transaction Amount", df['amount'].max())

# -------------------
# Display DataFrames
# -------------------
st.subheader("All Transactions")
st.dataframe(df.style.highlight_max(subset=['amount'], color='lightcoral'))

st.subheader(f"Filtered Transactions for Account {selected_account}")
st.dataframe(filtered_df)

st.subheader("Suspicious Transactions")
st.dataframe(df[df['suspicious']])

# -------------------
# Charts
# -------------------
st.subheader("Suspicious Transactions per Account")
suspicious_counts = df[df['suspicious']].groupby('account_id').size()
st.bar_chart(suspicious_counts)

st.subheader("Suspicious vs Normal Transactions")
labels = ['Suspicious', 'Normal']
sizes = [df['suspicious'].sum(), len(df)-df['suspicious'].sum()]
fig1, ax1 = plt.subplots()
ax1.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
ax1.axis('equal')
st.pyplot(fig1)
