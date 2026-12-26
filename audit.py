import json

def is_age_over_90(age):
    return age > 90

with open("sample_keys.json") as file:
    keys = json.load(file)

for key in keys: 
	if is_age_over_90(key["age"]): 
	    print(f"{key['name']} is over 90 days old")
	else: 
		print(f"{key['name']} is fine")
