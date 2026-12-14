# Question 6A: Fetch Live openFDA FAERS Adverse Event Reports
#
# Write a Python script with:
# 1. `fetch_faers_reports(drug_name: str, limit: int = 5) -> list[dict]`
#    - Endpoint URL: "https://api.fda.gov/drug/event.json"
#    - Query params:
#        {"search": f'patient.drug.medicinalproduct:"{drug_name}"', "limit": limit}
#    - Call `requests.get(url, params=params, timeout=15)` and
#      `response.raise_for_status()` inside `try / except requests.RequestException as err:`.
#      (If an error happens, print the error message and return [].)
#    - Return `response.json().get("results") or []`.
#
# 2. `extract_reactions(report: dict | None) -> list[str]`
#    - Safely extracts unique, Title-Cased `reactionmeddrapt` values for a
#      single report (order preserved, never crashes on None/missing keys).
#
# 3. Inside `if __name__ == "__main__":`:
#    - Fetch 5 live reports for "ATORVASTATIN".
#    - Print how many reports were fetched.
#    - Loop through each report and print its `safetyreportid`, `serious` flag,
#      and its cleaned reaction list.

# Write your solution below:
