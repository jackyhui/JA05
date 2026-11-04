#!/bin/bash
# Double-click this file. It gets this project ready.
#
# It uses the Python that came inside Thonny, so there is no admin password
# to type and nothing is downloaded from the internet.

cd "$(dirname "$0")" || exit 1

echo "Looking for Python inside Thonny..."
PY="$(ls -d /Applications/Thonny.app/Contents/Frameworks/Python.framework/Versions/*/bin/python3 2>/dev/null | tail -1)"

if [ -z "$PY" ]; then
    echo ""
    echo "Thonny was not found in /Applications."
    echo "Stop here and tell your teacher."
    echo ""
    read -n 1 -s -r -p "Press any key to close this window."
    exit 1
fi

echo "Found: $PY"
echo ""
echo "Making the .venv folder. This takes a few seconds..."
"$PY" -m venv .venv || {
    echo "Could not make .venv. Tell your teacher."
    read -n 1 -s -r -p "Press any key to close this window."
    exit 1
}

mkdir -p my_work

echo ""
./.venv/bin/python -c "import tkinter; print('tkinter works:', tkinter.TkVersion)"
./.venv/bin/python -c "import sys; print('python is:', sys.version.split()[0])"

# Is the Cline extension there yet? Not fatal - step 3 of CLINE_SETUP.md
# installs it - but better to find out now than in ten minutes.
if command -v code >/dev/null 2>&1; then
    if code --list-extensions 2>/dev/null | grep -qi '^saoudrizwan.claude-dev$'; then
        echo "Cline extension: installed"
    else
        echo "Cline extension: NOT installed yet - see step 3 of CLINE_SETUP.md"
    fi
else
    echo "Cline extension: cannot check - see step 3 of CLINE_SETUP.md"
fi

echo ""
echo "Done. Now open THIS folder in VS Code:  File > Open Folder > 20261104_L7"
echo ""
read -n 1 -s -r -p "Press any key to close this window."
