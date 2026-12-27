import json
from datetime import date

def is_root(user):
    return user == "<root_account>"

def is_age_over_90(age):
    return age > 90

def date_to_age(created):
    date_created = date.fromisoformat(created)
    age = (date.today() - date_created).days
    return age

def is_never_used(last_used):
    return last_used is None

with open("sample_keys.json") as file:
    keys = json.load(file)

for key in keys:
    age = date_to_age(key["created"])
    findings = []
    if is_age_over_90(age):
	    findings.append(f"{age} days old, over the 90-day limit")
    if is_never_used(key["last_used"]):
        findings.append("never used")
    elif is_age_over_90(date_to_age(key["last_used"])):
        findings.append("unused for over 90 days")
    if key["is_admin"]: 
        findings.append("admin user")
    if is_root(key["user"]):
        findings.append("root account key")
    if findings: 
        print (f"{key['name']}: {findings}")
    else: 
	    print(f"{key['name']}: fine")
