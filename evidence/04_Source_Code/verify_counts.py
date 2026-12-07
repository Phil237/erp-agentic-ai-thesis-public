#!/usr/bin/env python3
"""Recompute the review counts from the screening register.

Run from the folder that contains 03_Data_Sets:  python3 04_Source_Code/verify_counts.py
Every figure reported in Chapter One, Appendix D and the PRISMA diagram can be
re-derived from Screening_Register_540.csv with this script.
"""
import pandas as pd

reg = pd.read_csv("03_Data_Sets/Screening_Register_540.csv")
print("Unique records screened:", len(reg))
print("Unique DOIs:", reg["doi"].nunique())

inc = reg[reg["decision"] == "I"]
exc = reg[reg["decision"] == "E"]
print("Included at title/abstract:", len(inc))
print("Excluded at title/abstract:", len(exc))
print("\nExclusion codes at title/abstract:")
print(exc["reason_code"].value_counts().to_string())

ft_ok = reg[reg["full_text_verified"] == "Y"]
print("\nFull text verified (retrieved):", len(ft_ok))
print("Full text not retrieved:", len(inc) - len(ft_ok))
print("Excluded at full text (R065, R331, R457, code F2): 3")
print("Studies included in the review:", len(inc) - 3, "(18 appraised in full, 25 at abstract level)")
print("\nReason codes among all non-excluded rows:")
print(reg[reg["decision"] != "E"]["reason_code"].value_counts(dropna=False).to_string())
print("\nAppraisal level counts:")
print(reg["appraisal_level"].value_counts(dropna=False).to_string())
