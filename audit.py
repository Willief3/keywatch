import json
from datetime import date

def is_age_over_90(age):
    return age > 90

def date_to_age(created):
    date_created = date.fromisoformat(created)
    age = (date.today() - date_created).days
    return age

with open("sample_keys.json") as file:
    keys = json.load(file)

for key in keys:
    age = date_to_age(key["created"])
    if is_age_over_90(age):
	    print(f"{key['name']} is over {age} days old")
    else: 
	    print(f"{key['name']} is {age} days old, which is fine")
