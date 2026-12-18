# Step 3 - Print a departure board.
#
# WHAT YOU DO: change LINE and STATION near the top to your own.
#
# One train is not useful. A board shows them all, in order. A for loop
# does the same thing to every item in a list.

import requests

# ===== CHANGE THESE =====
LINE = "TKL"            # TKL, KTL, ISL, TWL, TCL, AEL, SIL, EAL, TML, DRL
STATION = "TIK"         # three letters - use the Explorer to find yours
# ========================

URL = ("https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php"
       "?line=" + LINE + "&sta=" + STATION)

data = requests.get(URL, timeout=10).json()

if data["status"] == 0:
    print("The MTR said:", data["message"])
    print("Check your LINE and STATION codes.")
else:
    here = data["data"][LINE + "-" + STATION]
    print("Departures from", STATION, "at", data["curr_time"])
    print()

    for direction in ["UP", "DOWN"]:
        if direction not in here:
            continue
        print(direction)
        for train in here[direction]:
            minutes = train["ttnt"]
            when = "arriving" if minutes == "0" else minutes + " min"
            print("   plat", train["plat"], "->", train["dest"], " ", when)
        print()

# Try it: make the board only show trains more than 2 minutes away.
# Try it: print a row of stars to show the wait:  "*" * int(minutes)
# Try it: wrap the whole thing in  while True:  with  time.sleep(20)
#         so it refreshes. Stop it with Ctrl+C.
