import pandas as pd
import numpy as np

policy = pd.read_csv("policy_sales_data.csv")

policy["Policy_Purchase_Date"] = pd.to_datetime(policy["Policy_Purchase_Date"])
policy["Policy_Start_Date"] = pd.to_datetime(policy["Policy_Start_Date"])
claim_days = [7, 14, 21, 28]

eligible = policy[policy["Policy_Purchase_Date"].dt.day.isin(claim_days)]

claims_2025 = eligible.sample(frac=0.30)

claims_2025["Claim_Date"] = claims_2025["Policy_Start_Date"]
claims_2025["Claim_Amount"] = 10000
claims_2025["Claim_Type"] = 1
four_year = policy[policy["Policy_Tenure"] == 4]

claims_2026 = four_year.sample(frac=0.10)

dates_2026 = pd.date_range("2026-01-01", "2026-02-28")

claims_2026["Claim_Date"] = np.random.choice(dates_2026, len(claims_2026))
claims_2026["Claim_Amount"] = 10000
claims_2026["Claim_Type"] = 2
claims = pd.concat([claims_2025, claims_2026])

claims = claims.reset_index(drop=True)

claims["Claim_ID"] = range(1, len(claims) + 1)

claims = claims[[
    "Claim_ID",
    "Customer_ID",
    "Vehicle_ID",
    "Claim_Amount",
    "Claim_Date",
    "Claim_Type"
]]

claims.to_csv("claims_data.csv", index=False)

print("Claims dataset created successfully!")