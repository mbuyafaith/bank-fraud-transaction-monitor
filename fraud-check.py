import pandas as pd
from datetime import datetime

print("=" * 60)
print("BANK FRAUD TRANSACTION MONITOR - Faith Mbuya")
print("=" * 60)
print("")

df = pd.read_csv("transactions.csv")
df["Date"] = pd.to_datetime(df["Date"])

print(f"Total Transactions Checked: {len(df)}")
print(f"Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")
print(f"Total Money Moved: KSh {df['Amount'].sum():,}")
print("")

alerts = []

print("--- RULE 1: HIGH VALUE > KSh 100,000 ---")
high_value = df[df["Amount"] > 100000]

if len(high_value) == 0:
    print("No high value transactions found.")
else:
    for _, row in high_value.iterrows():
        print(f"FLAG: {row['Customer']} - {row['Type']} KSh {row['Amount']:,} on {row['Date'].date()} via {row['Channel']}")
        alerts.append({
            "Customer": row["Customer"],
            "Account": row["Account"],
            "Date": row["Date"].date(),
            "Reason": "High Value > 100,000",
            "Amount": row["Amount"],
            "Risk": "MEDIUM"
        })
print("")

print("--- RULE 2: MULTIPLE WITHDRAWALS SAME DAY ---")
withdrawals = df[df["Type"] == "Withdrawal"].copy()
withdrawals["Date_Only"] = withdrawals["Date"].dt.date

daily_counts = withdrawals.groupby(["Date_Only", "Account", "Customer"]).size().reset_index(name="Count")
suspicious_daily = daily_counts[daily_counts["Count"] >= 2]

if len(suspicious_daily) == 0:
    print("No multiple withdrawal cases.")
else:
    for _, row in suspicious_daily.iterrows():
        print(f"FLAG: {row['Customer']} ({row['Account']}) made {row['Count']} withdrawals on {row['Date_Only']}")
        total_that_day = withdrawals[(withdrawals["Account"]==row["Account"]) & (withdrawals["Date_Only"]==row["Date_Only"])]["Amount"].sum()
        print(f"      Total withdrawn that day: KSh {total_that_day:,}")
        alerts.append({
            "Customer": row["Customer"],
            "Account": row["Account"],
            "Date": row["Date_Only"],
            "Reason": f"Multiple Withdrawals - {row['Count']} times in one day",
            "Amount": total_that_day,
            "Risk": "HIGH"
        })
print("")

print("--- RULE 3: VERY LARGE > KSh 200,000 - HIGH RISK ---")
very_large = df[df["Amount"] > 200000]

if len(very_large) == 0:
    print("No very large transactions.")
else:
    for _, row in very_large.iterrows():
        print(f"URGENT: {row['Customer']} - KSh {row['Amount']:,} on {row['Date'].date()} - CALL MANAGER NOW")
        alerts.append({
            "Customer": row["Customer"],
            "Account": row["Account"],
            "Date": row["Date"].date(),
            "Reason": "Very Large > 200,000",
            "Amount": row["Amount"],
            "Risk": "CRITICAL"
        })
print("")

print("--- RULE 4: ATM WITHDRAWAL PATTERN ---")
atm_withdrawals = df[(df["Type"]=="Withdrawal") & (df["Channel"]=="ATM")]
atm_by_customer = atm_withdrawals.groupby("Customer").size().sort_values(ascending=False)

print("ATM Withdrawals by Customer:")
print(atm_by_customer)
print("")

for customer, count in atm_by_customer.items():
    if count >= 3:
        print(f"FLAG: {customer} used ATM {count} times - Check if card is stolen")
        alerts.append({
            "Customer": customer,
            "Account": "Multiple",
            "Date": "Multiple",
            "Reason": f"Frequent ATM Use - {count} times",
            "Amount": 0,
            "Risk": "MEDIUM"
        })
print("")

print("--- RULE 5: SUMMARY BY BRANCH ---")
by_branch = df.groupby("Branch")["Amount"].agg(["count","sum"]).sort_values("sum", ascending=False)
print(by_branch)
print("")

by_type = df.groupby("Type")["Amount"].agg(["count","sum"])
print("--- SUMMARY BY TYPE ---")
print(by_type)
print("")

print("=" * 60)
print("FINAL FRAUD ALERT REPORT")
print("=" * 60)

if len(alerts) == 0:
    print("No fraud alerts. All transactions look clean.")
else:
    alerts_df = pd.DataFrame(alerts)
    print(f"Total Alerts: {len(alerts_df)}")
    print("")
    print(alerts_df.sort_values("Risk", ascending=False))
    print("")
    print("Risk Levels:")
    print(f"CRITICAL: {(alerts_df['Risk']=='CRITICAL').sum()} - Act NOW")
    print(f"HIGH: {(alerts_df['Risk']=='HIGH').sum()} - Review Today")
    print(f"MEDIUM: {(alerts_df['Risk']=='MEDIUM').sum()} - Review This Week")
    print("")
   
    alerts_df.to_excel("fraud-alerts.xlsx", index=False)
    df.to_excel("all-transactions.xlsx", index=False)
    print("Saved: fraud-alerts.xlsx")
    print("Saved: all-transactions.xlsx")
    print("Give fraud-alerts.xlsx to your Fraud Manager.")

print("")
print("Done! - Faith Mbuya")
