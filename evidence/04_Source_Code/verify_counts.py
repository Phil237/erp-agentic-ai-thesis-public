#!/usr/bin/env python3
"""Recompute the review counts from the screening register and the RIS exports.

Run from the folder that contains 03_Data_Sets:  python3 04_Source_Code/verify_counts.py
Every figure reported in Chapter One, Appendix D and the PRISMA diagram is re-derived here.
Expected results are asserted, so the script fails loudly if the data and the thesis diverge.
"""
import pandas as pd

reg = pd.read_csv("03_Data_Sets/Screening_Register_540.csv")
assert len(reg) == 540 and reg["doi"].nunique() == 540
inc = reg[reg["decision"] == "I"]
exc = reg[reg["decision"] == "E"]
print("Unique records screened:", len(reg))
print("Included at title/abstract:", len(inc), "| excluded:", len(exc))
assert (len(inc), len(exc)) == (52, 488)
print("\nExclusion codes at title/abstract:\n" + exc["reason_code"].value_counts().to_string())

status = reg["final_status"].value_counts()
print("\nFinal status:\n" + status.to_string())
assert status["Included, full text"] == 22
assert status["Included, abstract level only"] == 22
assert status["Excluded at full text (F2)"] == 8
print("\nRead in full text:", 22 + 8, "| not retrieved:", 22, "| included:", 44)

final = reg[reg["final_status"].str.startswith("Included")]
print("\nIncluded by year:\n" + final["year"].value_counts().sort_index().to_string())
print("\nIncluded by stream (a record counts in every stream it belongs to):")
for s in ["S1", "S2", "S3", "S4", "S5"]:
    n_ta = inc["streams"].str.split(";").apply(lambda x: s in x).sum()
    n_ft = final["streams"].str.split(";").apply(lambda x: s in x).sum()
    print(f"  {s}: {n_ta} at title/abstract, {n_ft} after full text")
multi = reg["streams"].str.count(";") + 1
print("\nRecords in more than one stream:", (multi > 1).sum(), "of 540;", (inc['streams'].str.count(';') > 0).sum(), "of 52 included")

print("\nEnterprise-system term in title/abstract/keywords:",
      (reg["erp_term_in_title_abstract_keywords"] == "Y").sum(), "of 540")
print("Phenomenon term in title/abstract/keywords:",
      (reg["phenomenon_term_in_title_abstract_keywords"] == "Y").sum(), "of 540")
both = ((reg["erp_term_in_title_abstract_keywords"] == "Y") & (reg["phenomenon_term_in_title_abstract_keywords"] == "Y")).sum()
print("Both:", both)
print("Records without abstract:", (reg["abstract_chars"] == 0).sum())
ft = pd.read_csv("03_Data_Sets/Extraction_full_text.csv")
print("\nExtraction rows:", len(ft))
print(ft["Relationship"].value_counts().to_string())
print(ft["Proximity"].value_counts().to_string())
assert len(ft) == 22
