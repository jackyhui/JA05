# hk.py - ONLY needed if "Tools > Manage packages" would not install
# requests (no internet, school filter, whatever).
#
# If you are stuck, change the top of a step file from
#       import requests
#       data = requests.get(URL, timeout=10).json()
# to
#       from hk import get_json
#       data = get_json(URL)
#
# It does the same job using only what Python already has.

import json
import ssl
import urllib.request
import certifi


def get_json(url):
    """Ask a web address for data, and hand back the answer as Python."""
    ctx = ssl.create_default_context(cafile=certifi.where())
    with urllib.request.urlopen(url, timeout=10, context=ctx) as r:
        return json.load(r)
