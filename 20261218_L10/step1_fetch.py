# Step 1 - Ask the MTR for data, and look at what comes back.
#
# WHAT YOU DO: run it. Do not change anything yet.
#
# If this fails with "No module named requests", you skipped the install.
# Thonny menu:  Tools > Manage packages...  search  requests  > Install
#
# This asks a real MTR server, so the answer is different every time you
# run it. The trains keep moving.

import requests

URL = "https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php?line=TKL&sta=TIK"

data = requests.get(URL, timeout=10).json()

print(data)

# Try it: run it twice, ten seconds apart. What changed?
# Try it: turn the Wi-Fi off and run it, so you know what that error
#         looks like when it happens later.
