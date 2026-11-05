#!/bin/bash
# Double-click this to open the JA05 Launcher.
#
# It runs on the Python that came inside Thonny, so there is nothing to
# install and no password to type.

cd "$(dirname "$0")" || exit 1

PY="$(ls -d /Applications/Thonny.app/Contents/Frameworks/Python.framework/Versions/*/bin/python3 2>/dev/null | tail -1)"

if [ -z "$PY" ]; then
    echo ""
    echo "Thonny was not found in /Applications."
    echo "The launcher needs it. Stop here and tell your teacher."
    echo ""
    read -n 1 -s -r -p "Press any key to close this window."
    exit 1
fi

exec "$PY" "$(dirname "$0")/ja05_launcher.py"
