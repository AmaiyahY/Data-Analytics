contact_info = {
    "name": "Nancy Drew",
    "address": "256 Nancy Drew road",
    "city": "Wilmington",
    "state": "DE",
    "zip": "19801"}

print(contact_info["city"])

# Printing using the multi-line
print(f"""{contact_info["name"]}
{contact_info["address"]}
{contact_info["city"]}
{contact_info["state"]}
{contact_info["zip"]}
""")

# Removing the "Name" value
#contact_info.pop("name") #<-- Wrong function? <--- Update: not wrong, just had to print

#Attempt #2
#---------------
del contact_info["name"] # <--- Alternate version
print(contact_info)

# Updating directory
full_name = {"first name": "Nancy", "last name": "Drew"}
full_name.update({"honorific": "Ms."})
contact_info.update({"full_name": full_name})
print(contact_info)

# Printing the new address
print(f"""{contact_info["full_name"]}
{contact_info["address"]}
{contact_info["city"]} {contact_info["state"]} {contact_info["zip"]}
""")

