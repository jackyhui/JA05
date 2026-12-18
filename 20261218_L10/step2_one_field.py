# Step 2 - Dig out ONE number.
#
# WHAT YOU DO: run it, then follow the path in the comments.
#
# Step 1 printed everything at once. Most of the time you only want one
# piece, so here you reach in and take it.
#
# The answer is a box inside a box inside a box. Each [" "] opens one:
#
#     data                     the whole answer
#     data["data"]             the part about stations
#     data["data"]["TKL-TIK"]  this line, this station
#     ...["UP"]                trains going one direction  (a LIST)
#     ...["UP"][0]             the FIRST train in that list
#     ...["ttnt"]              minutes until it arrives

import requests

URL = "https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php?line=TKL&sta=TIK"

data = requests.get(URL, timeout=10).json()

station = data["data"]["TKL-TIK"]
first = station["UP"][0]

print("destination:", first["dest"])
print("platform:   ", first["plat"])
print("minutes:    ", first["ttnt"])

# Try it: change [0] to [1]. Which train do you get now?
# Try it: print(station["DOWN"][0]) - the other direction.
# Try it: print(first) on its own. How many fields does one train have?
