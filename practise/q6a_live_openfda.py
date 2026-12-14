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

import requests

def fetch_faers_reports(drug_name: str , limit : int =5) -> list[dict]:
    url = "https://api.fda.gov/drug/event.json"
    params = {"search": f'patient.drug.medicinalproduct:"{drug_name}"', "limit": limit}
    
    try:
        response = requests.get(url,params=params, timeout =15)
        response.raise_for_status()
        return (response.json().get("results") or [])
    except (requests.exceptions.RequestException,ValueError) as err:
        print(f"Error fetching FAERS data for {drug_name}: {err}")
        return [] 

def extract_reactions( patient: dict | None) -> list[str]:
    """returns unique titled-case reaction PTs for a single report"""
    cleaned_reaction = [ str(reaction.get("reactionmeddrapt") or "").strip().title()
                        for reaction in (patient or {}).get("reaction") or [] 
                         if reaction and str(reaction.get("reactionmeddrapt") or "").strip()]
    return list(dict.fromkeys(cleaned_reaction))

if __name__ == "__main__":
    reports = fetch_faers_reports("ATORVASTATIN",5)
    print(f"Fetched {len(reports)} reports")
    for report in reports :
        if not report:
            continue
        count_reports +=1
        safetyreportid = report.get("safetyreportid") or "Unknown"
        is_serious = report.get("serious","Unknown")
        patient = report.get("patient") or {}
        print(f"Safety Report Id: {safetyreportid} | Serious: {is_serious} | {extract_reactions(patient)}")