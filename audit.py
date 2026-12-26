def is_age_over_90(age):
	return age > 90

keys = [
    {"name":"Key 1", "age": 90},
    {"name":"Key 2", "age": 120},
    {"name":"Key 3", "age": 30},
    {"name":"Key 4", "age": 96},
]

for key in keys: 
	if is_age_over_90(key["age"]): 
	    print(f"{key['name']} is over 90 days old")
	else: 
		print(f"{key['name']} is fine")
