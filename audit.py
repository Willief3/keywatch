import json
from datetime import date

def is_age_over_90(age):
    return age > 90

def date_to_age(created):
    date_created = date.fromisoformat(created)
    age = (date.today() - date_created).days
    return age

def last_used(never_used):
    return never_used is None

with open("sample_keys.json") as file:
    keys = json.load(file)

for key in keys:
    age = date_to_age(key["created"])
    findings = []
    if is_age_over_90(age):
	    findings.append(f"{age} days old, over the 90-day limit")
    if last_used(key["last_used"]):
        findings.append(f"{key['name']} has never been used")
    if findings: 
        print (f"{key['name']}: {findings}")
    else: 
	    print(f"{key['name']}: fine")
