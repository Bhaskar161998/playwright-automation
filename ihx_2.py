# import pandas as pd
# import os

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# INPUT_DIR = os.path.join(BASE_DIR, "input_files")

# status_file = os.path.join(INPUT_DIR, "Status_26.03.2026.xlsx")
# sap_file = os.path.join(INPUT_DIR, "SAP_Dump.xlsx")
# output_file = os.path.join(BASE_DIR, "Final_Output.xlsx")

# # Load files
# status_df = pd.read_excel(status_file)
# sap_df = pd.read_excel(sap_file, sheet_name="BILLING")

# # Clean columns
# def clean_columns(df):
#     df.columns = (
#         df.columns
#         .str.strip()
#         .str.replace(" ", "")
#         .str.replace("_", "")
#         .str.lower()
#     )
#     return df

# status_df = clean_columns(status_df)
# sap_df = clean_columns(sap_df)

# print("STATUS:", status_df.columns.tolist())
# print("SAP:", sap_df.columns.tolist())

# # ✅ KEY MAPPING (UPDATED)
# status_keys = ["chequeno", "ccnnumber"]
# sap_keys = ["reference", "assignment"]

# # Convert to string
# for col in status_keys:
#     status_df[col] = status_df[col].astype(str).str.strip()

# for col in sap_keys:
#     sap_df[col] = sap_df[col].astype(str).str.strip()

# # Remove duplicates
# sap_df = sap_df.drop_duplicates(subset=sap_keys, keep="first")

# # Merge
# merged_df = pd.merge(
#     status_df,
#     sap_df,
#     left_on=status_keys,
#     right_on=sap_keys,
#     how="left"
# )

# # Report
# matched = merged_df.dropna(subset=["reference"])
# unmatched = merged_df[merged_df["reference"].isna()]

# print(f"✅ Matched: {len(matched)}")
# print(f"⚠️ Unmatched: {len(unmatched)}")

# # Save
# merged_df.to_excel(output_file, index=False)

# print("🎯 Done! File saved:", output_file)



































import pandas as pd
import os
from datetime import datetime
import glob

# -------------------------------
# PATH SETUP
# -------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Auto-pick Status file
status_files = glob.glob(os.path.join(BASE_DIR, "input_files", "Status*.xlsx"))
if not status_files:
    raise FileNotFoundError("❌ No Status file found in input_files")

STATUS_FILE = status_files[0]
SAP_FILE = os.path.join(BASE_DIR, "input_files", "SAP_Dump.xlsx")

print("📄 Using Status File:", STATUS_FILE)

# Output folder
folder_name = "Final_Output_" + datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_DIR = os.path.join(BASE_DIR, folder_name)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------------------------------
# READ FILES
# -------------------------------
status_df = pd.read_excel(STATUS_FILE, engine="openpyxl")
sap_rtgs = pd.read_excel(SAP_FILE, sheet_name="RTGS", engine="openpyxl")
sap_billing = pd.read_excel(SAP_FILE, sheet_name="BILLING", engine="openpyxl")

# -------------------------------
# CLEAN COLUMN NAMES
# -------------------------------
status_df.columns = status_df.columns.str.strip()
sap_rtgs.columns = sap_rtgs.columns.str.strip()
sap_billing.columns = sap_billing.columns.str.strip()

print("📊 STATUS COLUMNS:", list(status_df.columns))

# -------------------------------
# DYNAMIC COLUMN FINDER
# -------------------------------
def find_column(df, keywords):
    for col in df.columns:
        for k in keywords:
            if k.lower() in col.lower():
                return col
    raise Exception(f"❌ Column not found: {keywords}")

# Detect key columns
status_claim = find_column(status_df, ["ccn"])
status_utr = find_column(status_df, ["cheque"])

sap_rtgs_ref = find_column(sap_rtgs, ["reference"])
sap_billing_claim = find_column(sap_billing, ["tpaid", "claim"])

print("✅ Detected Columns:")
print("   Claim:", status_claim)
print("   UTR:", status_utr)
print("   RTGS Ref:", sap_rtgs_ref)
print("   Billing Claim:", sap_billing_claim)

# -------------------------------
# CLEAN DATA
# -------------------------------
for df, col in [(status_df, status_claim), (status_df, status_utr)]:
    df[col] = df[col].astype(str).str.strip()

for df, col in [(sap_rtgs, sap_rtgs_ref), (sap_billing, sap_billing_claim)]:
    df[col] = df[col].astype(str).str.strip()

# Remove blank keys
status_df = status_df[
    (status_df[status_claim] != "") &
    (status_df[status_utr] != "") &
    (status_df[status_claim].str.lower() != "nan") &
    (status_df[status_utr].str.lower() != "nan")
]

# -------------------------------
# REMOVE DUPLICATES IN SAP
# -------------------------------
sap_rtgs = sap_rtgs.drop_duplicates(subset=[sap_rtgs_ref])
sap_billing = sap_billing.drop_duplicates(subset=[sap_billing_claim])

# -------------------------------
# MERGE DATA
# -------------------------------
merged = pd.merge(
    status_df,
    sap_rtgs,
    left_on=status_utr,
    right_on=sap_rtgs_ref,
    how="left",
    suffixes=("", "_RTGS")
)

merged = pd.merge(
    merged,
    sap_billing,
    left_on=status_claim,
    right_on=sap_billing_claim,
    how="left",
    suffixes=("", "_BILLING")
)

# -------------------------------
# COLUMN-WISE UPDATE (ONLY STATUS COLUMNS)
# -------------------------------
final_df = pd.DataFrame()

for col in status_df.columns:
    col_rtgs = col + "_RTGS"
    col_bill = col + "_BILLING"

    if col_rtgs in merged.columns and col_bill in merged.columns:
        final_df[col] = merged[col_rtgs].combine_first(merged[col_bill]).combine_first(merged[col])
    elif col_rtgs in merged.columns:
        final_df[col] = merged[col_rtgs].combine_first(merged[col])
    elif col_bill in merged.columns:
        final_df[col] = merged[col_bill].combine_first(merged[col])
    else:
        final_df[col] = merged[col]

# -------------------------------
# REMOVE DUPLICATES
# -------------------------------
final_df = final_df.drop_duplicates(subset=[status_claim, status_utr])

print("✅ Final Row Count:", len(final_df))

# -------------------------------
# CREATE NEW FILE NAME
# -------------------------------
file_name = os.path.basename(STATUS_FILE)

if file_name.endswith(".xlsx"):
    new_file_name = file_name.replace(".xlsx", "_UPDATED.xlsx")
else:
    new_file_name = file_name + "_UPDATED.xlsx"

OUTPUT_FILE = os.path.join(OUTPUT_DIR, new_file_name)

# -------------------------------
# SAVE OUTPUT
# -------------------------------
final_df.to_excel(OUTPUT_FILE, index=False)

print("🎯 Updated file created:", OUTPUT_FILE)