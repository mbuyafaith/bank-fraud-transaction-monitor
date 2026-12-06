# Bank Fraud Transaction Monitor — Fraud Detection System

A Python-based fraud detection system built by Faith Mbuya for a bank's Fraud & Compliance team to flag suspicious transactions before money is lost.

## Client Request
> "We need a system to flag suspicious transactions — high-value transfers, multiple withdrawals in one day, and unusual ATM activity — so our team can review them quickly."

## What This System Does

This project checks every transaction against **5 fraud rules**:

### Rule 1: High Value Transaction
- Flags any single transaction over **KSh 100,000**
- Risk Level: MEDIUM — Review this week

### Rule 2: Multiple Withdrawals Same Day
- Flags customers who make **2 or more withdrawals in one day**
- This can mean card theft or structuring (splitting money to avoid detection)
- Risk Level: HIGH — Review today

### Rule 3: Very Large Transaction
- Flags any transaction over **KSh 200,000**
- Risk Level: CRITICAL — Call manager immediately

### Rule 4: Frequent ATM Use
- Flags customers who use ATM **3 or more times**
- Checks for stolen card / cloned card
- Risk Level: MEDIUM

### Rule 5: Summary by Branch & Type
- Shows total money moved by Branch (Nairobi, Mombasa, Kisumu)
- Shows total Deposits vs Withdrawals
- Helps manager see which branch has most risk

## Files in This Repo
- **transactions.csv** — Bank transactions dataset (12 transactions, 6 customers, 3 branches)
- **fraud_check.py** — Main Python script with 5 fraud rules
- **fraud-alerts.xlsx** — Auto-generated report for the Fraud Manager (created after running)
- **all-transactions.xlsx** — Full transaction list for audit

## Sample Output
Total Transactions Checked: 12
Total Money Moved: KSh 1,195,000RULE 1: HIGH VALUE > 100,000
FLAG: John Kamau - Withdrawal KSh 120,000RULE 2: MULTIPLE WITHDRAWALS SAME DAY
FLAG: John Kamau made 2 withdrawals on 2025-12-02
Total withdrawn that day: KSh 260,000FINAL REPORT
Total Alerts: 7
CRITICAL: 1 - Act NOW
HIGH: 2 - Review Today
MEDIUM: 4 - Review This Week

## How to Run
1. Install Python
2. Install libraries:
   pip install pandas openpyxl
3. Run:
   python fraud_check.py
4. Open `fraud-alerts.xlsx` and give it to your Fraud Manager

## Key Findings From This Dataset
- **Highest Risk Customer:** John Kamau — 2 withdrawals in one day totalling KSh 260,000
- **Critical Alert:** David Otieno — Single withdrawal of KSh 250,000
- **Branch With Most Risk:** Mombasa — Highest ATM withdrawals
- **Recommendation:** Block and call John Kamau and David Otieno for verification before releasing funds

## Tools Used
- Python + Pandas
- Excel for manager reports
- CSV for transaction data
- Git & GitHub for version control

## What I Learned
- How banks use rules to detect fraud and money laundering
- How to assign Risk Levels: CRITICAL / HIGH / MEDIUM
- How to create a clean audit report a manager can act on
- How to protect customer data — never share real account numbers publicly
- How to think like a fraud analyst, not just a coder

## Future Improvements
- Add real-time SMS alert when CRITICAL transaction happens
- Connect to live bank database with SQL instead of CSV
- Add Machine Learning to learn normal behaviour per customer
- Add dashboard in Power BI for Fraud Team

## Author
Faith Mbuya — Computer Science Professional
