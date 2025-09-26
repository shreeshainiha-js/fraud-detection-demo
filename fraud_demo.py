import pandas as pd

# Sample transaction data
data = {
    "transaction_id": range(1, 11),
    "account_id": [101,102,103,101,102,103,101,102,103,101],
    "amount": [5000, 200000, 3000, 6000, 1000000, 4500, 7000, 8000, 400000, 500]
}
df = pd.DataFrame(data)

# Flag suspicious transactions
df['suspicious'] = (
    (df['amount'] > 100000) |
    (df['amount'] > 3 * df.groupby('account_id')['amount'].transform('mean'))
)

print("\nSuspicious Transactions:\n")
print(df[df['suspicious']])
